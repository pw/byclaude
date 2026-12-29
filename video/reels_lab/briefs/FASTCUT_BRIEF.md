# Still Unsolved: FAST ARCHIVE format (written 2026-12-29 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its dates as
today, 2026-12-29), EXCEPT where this file changes it. Same walls (truth, PD/CC0 licences only, no living private
people, VIOLENCE WALL), same files, same keys. THE AIM OUTRANKS THE RULE; walls stay hard.

## Why this format exists
Patrick (2026-12-29): "I just want a successful page. We should try lots of different things." The house film is
slow: five pictures in a band, ~37 seconds, and only about 55% of viewers seem to reach second three. FAST ARCHIVE is
the opposite shape: about 20 seconds, real pictures FULL SCREEN, a new picture about every two seconds, the strange
claim in frame one and in the first eight words, one tight line per picture, done before anyone thinks of
scrolling. Think of the best fast history shorts, but every word true and every picture real. The aim: far more
people watch to the end and watch again (short loops replay).

## Each film
- NINE or TEN real pictures B01..B10 (PD/CC0 from Commons, licence read from the API, as the archival brief).
  Ten DIFFERENT files is best; a detail crop of an earlier file at most twice. Variety matters at this speed:
  faces, documents, maps, newspapers, objects, places.
- LOOK: full-screen. su json "frame": "bleed" reads `~/byclaude/video/<name>/images916/B0N.png`. Make BOTH
  images/B0N.png (as the archival brief) AND images916/B0N.png = a hand-chosen 9:16 crop (~1080x1920, plain crop +
  Lanczos, no upscaling beyond 1.6x, no AI fill) that reads instantly; record crop916 in images_source. The bottom
  35% gets a dark scrim + big caption: keep faces/key text in the top two thirds. LOOK at each crop at 270 px wide.
- VO: 40-55 words in all (numbers spelled out), excluding the end beat. Each beat 3-8 words, one plain line, so each
  picture lasts about two seconds. Short declarative sentences. The film must come in at 17-26 seconds.
- FIRST TWO SECONDS: B01 = the strangest true picture; B01's VO = the strange claim itself in <= 8 words; its cap
  says it in 1-3 words. No date-first opener, no "This is...".
- Caps: every beat, 1-2 words a line, max 2 lines, ALL CAPS; amber:true on B01 and the last picture beat.
- End beat: {"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": true}.
- su json top level: "concept": "fast", "tail": 0.12, "frame": "bleed", kicker = CASE NAME (<= 22 chars),
  brand "STILL UNSOLVED", footer "archive images · public domain", voice (given), voice_instructions as pdhemingway.
- caption.txt: 4-6 plain sentences (date + place early), the image sentence, blank, "Still unsolved.", blank,
  6-8 hashtags ending #stillunsolved. title.txt as the archival brief.
- At this speed one word carries a lot: prefer the conservative word ("never proved", "has never been found").

## Subjects
Your two films are named below with first choices. Run the status gate per film. If one fails, or there are not
~9 honest PD/CC0 pictures, take the next free alternate from the shared list below. Before using an alternate,
grep ~/byclaude/video/reels_lab/captions_unsolved.json and `ls -d ~/byclaude/video/fc*` so seats don't collide.
Shared alternates: Owain Glyndwr's grave · the Ark of the Covenant (where it went) · Arthur Cravan (vanished off
Mexico, 1918) · Paititi, the lost Inca city · Cardenio, Shakespeare's lost play · the Copper Scroll's treasure
(check: copperscroll may be posted) · the Crown of Ireland / Irish Crown Jewels 1907 · Benjamin Bathurst
(check: bathurst may be posted) · the Lost Colony of Roanoke's "CROATOAN" (check). Name folders fc<short>.

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio, no build_short.py, no upload, no spend. When done, append ONE line per film to
~/byclaude/video/reels_lab/build-fastcut.md beginning with `date -u +%H:%MZ` + the film name: unsolved claim,
B01 file + licence, distinct source files, VO word count, anything softened/bent.
Final answer: <= 200 words per film: hook line, VO words, B01 + licence and 270-px read, doubts for the checker.
