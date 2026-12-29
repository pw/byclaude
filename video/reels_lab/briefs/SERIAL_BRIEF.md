# Still Unsolved: SERIAL format (written 2026-12-29 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its dates as
today, 2026-12-29), EXCEPT where this file changes it. Same walls (truth, PD/CC0 licences only, no living private
people, VIOLENCE WALL), same files, same keys. THE AIM OUTRANKS THE RULE; walls stay hard.

## Why this format exists
Patrick (2026-12-29): "I just want a successful page. We should try lots of different things." Our diagnosis: about
1 view in 100 comes from a follower, so nothing compounds; none of 227 scripts ever gave anyone a reason to follow.
A SERIAL tells one case in THREE parts posted on three consecutive days. Each of parts 1 and 2 ends on a real open
question the record leaves open, then a plain reason to follow: "Part two tomorrow. Follow so you see it." The aim:
a stranger who liked part 1 follows, and sees part 2 in their feed. Make each part satisfying on its own (a stranger
may meet part 2 first: re-establish who/when in its first beat) AND make the next part feel necessary.

## Your serial = 3 films: <name>1, <name>2, <name>3 (folders ~/byclaude/video/<name>1 etc.)
- Each part: FIVE or SIX real pictures (B01..B05/B06), PD/CC0 from Commons as the archival brief says. 15-18
  pictures across the three parts; reuse a picture across parts at most once (a recap is fine).
- VO per part 85-110 words (numbers spelled out), each beat 10-24 words, plus the end beat.
- FIRST TWO SECONDS (every part): the strangest true picture and the claim on screen in frame one; the strange fact
  inside the first eight spoken words. No scene-setting opener ("In 1845..." is NOT a hook; "A hundred and
  twenty-nine men sailed into the ice and none came home" is).
- CLIFFHANGER: parts 1 and 2 end on a question that is genuinely open at that point in the telling and is answered
  (or deepened) by the next part. Never invent suspense, never imply something the record doesn't support, never
  tease a reveal the next part doesn't deliver. The tease must be TRUE about part 2.
- END BEAT parts 1 and 2: {"vo": "Part two, tomorrow. Follow so you see it.", "cap": "PART 2\nTOMORROW", "amber": true}
  (part 2: "Part three, tomorrow. Follow so you see it." / "PART 3\nTOMORROW"). Part 3 ends {"vo": "Still unsolved.",
  "cap": "STILL\nUNSOLVED", "amber": true}. Parts 1 and 2 must ALSO make clear the case is unsolved somewhere in
  the telling if they never say the stamp (the Page's promise).
- LOOK: full-screen pictures. su json uses "frame": "bleed", which reads `~/byclaude/video/<name>N/images916/B0N.png`.
  Make BOTH: images/B0N.png (as the archival brief) AND images916/B0N.png = a hand-chosen 9:16 crop (about 1080x1920,
  plain crop + Lanczos only, no upscaling beyond 1.6x, no AI fill) that keeps the subject readable; record the 9:16
  crop box in images_source as crop916. If a picture cannot survive a 9:16 crop, use a detail crop of it or choose
  another. LOOK at every 9:16 crop at 270 px wide; the bottom 35% gets a dark scrim + big caption, so keep faces and
  key text in the top two thirds.
- su json top level: "concept": "serial", "series": "<name>", "part": N, "badge": "PART N/3", kicker = CASE NAME
  (<= 22 chars), "frame": "bleed", brand "STILL UNSOLVED", footer "archive images · public domain", voice (given).
- caption.txt: starts "Part N of 3." then 5-8 plain sentences; parts 1-2 end that paragraph with "Part N+1 tomorrow."
  then the image sentence, blank line, "Still unsolved." (part 3) or "Follow for part N+1." (parts 1-2), blank,
  6-8 hashtags ending #stillunsolved.
- title.txt: "Part N/3: " + the usual title shape (<= ~100 chars).

## Your case and its three acts (a guide; reshape if the record supports a better split)
Given to you below. Run the status gate once for the whole case.

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio, no build_short.py, no upload, no spend. When done, append ONE line per part to
~/byclaude/video/reels_lab/build-serial.md beginning with `date -u +%H:%MZ` + the film name: the open question it
ends on (and that the next part really answers/deepens it), B01 file + licence, VO word count, anything bent.
Final answer: <= 250 words: per part the hook line, the cliffhanger, VO words, B01 + licence, doubts for the checker.
