# Still Unsolved: REAL FOOTAGE format (written 2026-12-30 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its dates as
today, 2026-12-30), EXCEPT where this file changes it. Same walls (truth, PD/CC0 licences only, no living private
people, VIOLENCE WALL), same files, same keys. THE AIM OUTRANKS THE RULE; walls stay hard.

## Why this format exists
Patrick (2026-12-29): "I just want a successful page. We should try lots of different things." Every film we have
posted is still pictures. The mandate names REAL MOTION as one of the untried shapes, at $0: public-domain film.
REAL FOOTAGE tells a genuinely unsolved case over moving archive film of the actual people, places and machines:
the man walking to the plane, the ship leaving harbour, the crowd on the quay. A stranger scrolling sees something
that MOVES and is obviously real and old in the first frame. Our one moving first beat so far (Le Prince's 1888
garden film) is the clearest picture of this idea.

## Each film
- 7 to 10 beats B01..B10, then the end beat. AT LEAST 5 beats (and B01, always) carry a real moving clip; the rest
  may be stills by the archival rules. Total 30-45 seconds.
- FOOTAGE SOURCES, licence read from the Commons API exactly as for pictures: Wikimedia Commons video files
  (.webm/.ogv/.mpg) tagged public domain or CC0 (PD-USGov for US Army / Navy / Signal Corps / NARA films; PD-US-expired
  or PD-US-not-renewed for newsreels published before 1931 or not renewed; PD-old for very early film). NOT allowed:
  CC BY / BY-SA, "no known restrictions" without a PD tag, YouTube, archive.org items without a clear PD statement on
  Commons, British Pathé / AP / Getty / Reuters (all licensed). Record each clip in images_source as
  {"img": "B03", "commons_file": "File:....webm", "licence": "...", "date": "...", "clip": [start_s, end_s], "motion": true}.
  ADDED 2026-12-31: Commons mirrors only a slice of the public film. The NATIONAL ARCHIVES catalog (catalog.archives.gov)
  is also allowed for FILMS MADE BY THE US GOVERNMENT ITSELF (Navy Photographic Center RG 428-NPC, Army Signal Corps
  RG 111, Coast Guard, NASA...): a federal work is public domain by statute (17 USC 105), so NARA's catalog default
  "Use: Undetermined" is fine for them (ruling, reels-owner 12-31). NOT allowed: any record marked "Restricted" or
  "Restricted - Possibly" (it may hold third-party material), and Universal Newsreel records AT NARA (they read
  "Restricted - Possibly"; a Universal reel on Commons with a verified PD tag is still fine). Record {"nara_naid": ...,
  "nara_title": ..., "nara_id": "428-NPC-...", "nara_use": "Undetermined",
  "licence": "PD-USGov (17 USC 105)", ...} instead of commons_file. The catalog API
  (api/v2) needs a key we don't have, but the website works in headless Chromium (Playwright, ~/.venv/bin/python):
  https://catalog.archives.gov/search?q=<words>&typeOfMaterials=Moving%20Images (285 'blimp' films, 134 online,
  tested 12-31); open each record page, read Use Restrictions, take the file link from the record. Still NOT allowed: anything NARA marks Restricted / Partly restricted, donated collections with
  third-party rights, and AP / Pathé / Getty / Reuters / Hearst / Fox Movietone material wherever it sits.
  Choose subjects FROM the film that exists: see briefs/FOOTAGE_SUBJECTS.md (scout list) before picking a case.
- CLIPS: cut each to 2-6 s of the most readable moving moment with ffmpeg (`-ss START -t LEN`, no audio), then make it
  9:16 at 1080x1920, 24-30 fps, H.264, saved as `~/byclaude/video/<name>/motion/B0N.mp4`. Two ways, choose per clip:
  (a) a hand-chosen 9:16 crop box when the subject survives it (record crop916); (b) if a 9:16 crop would lose the
  subject, the FULL frame scaled to 1080 wide, centred, over a blurred, darkened (~45% brightness) copy of itself
  filling the frame (record "fit": "blur"). Never AI upscaling, frame interpolation, colourising or AI fill; plain
  scale + crop is fine even when old film is soft (old film looking old is the point). Keep faces/key action in the
  top two thirds (the bottom 35% gets a dark scrim + caption).
  The builder SLOWS a clip evenly to fill its narration if the clip is shorter (never faster), so for a 3 s line give
  >= 2.5 s of footage; slowing past ~1.6x looks wrong, so match clip length to the line.
- In the su json, a moving beat has "img": "B0N" AND "motion": "<name>/motion/B0N.mp4" (path relative to
  ~/byclaude/video). Also write a still frame of that clip to images/B0N.png and images916/B0N.png (ffmpeg -frames:v 1
  at the clip's middle) so checkers and thumbnails have it.
- WATCH every clip at the size a phone shows it: extract 3 frames (start/middle/end) at 270 px wide and LOOK at them
  with the Read tool. A clip that is mostly scratches, black, or unreadable is not usable.
- TRUTH OF FOOTAGE (hardest rule): footage must show exactly what the line next to it says, or the line must say what
  it is ("Navy film of the same model of plane", "Miller, months earlier, in England"). A newsreel of a DIFFERENT
  ship/plane/day read as THE event is a lie, however good it looks. The checker presses hardest here.
- VO: 75-110 words (numbers spelled out), each beat 6-16 words. FIRST TWO SECONDS: B01 = the strangest real moving
  shot of the case; the strange fact inside the first eight words, ideally pointing at it ("This man flew into the
  fog and was never seen again."). No date-first opener, no question.
- Caps 1-3 words a line, max 2 lines, ALL CAPS; amber on B01 and the last picture beat. End beat
  {"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": true}.
- su json top level: "out": "short-su-<name>", "concept": "footage", "tail": 0.12, "frame": "bleed", kicker = CASE NAME
  (<= 22 chars), brand "STILL UNSOLVED", footer "archive film · public domain", voice (given), voice_instructions as
  pdhemingway.
- caption.txt: 4-6 plain sentences (date + place early), the footage sentence (what each film is and who made it, e.g.
  "Film: U.S. Army Signal Corps, 1944, public domain."), blank, "Still unsolved.", blank, 6-8 hashtags ending
  #stillunsolved. title.txt as the archival brief.

## Picture gate
If, after a real search, a case has fewer than 5 honest PD moving clips that show its own people/places/machines,
STOP that film and take the next subject on your list. Say in your report what you searched.

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio/TTS, no build_short.py, no upload, no spend. When done, append ONE line per film to
~/byclaude/video/reels_lab/build-footage.md beginning with `date -u +%H:%MZ` + the film name: unsolved claim, B01 file +
licence, number of moving beats and their source files, VO words, anything bent.
Final answer: <= 200 words per film: hook line, VO words, moving beats, B01 + licence and its 270-px read, doubts.
