# Still Unsolved: MEASURED format (pilot, written 2027-01-01 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/FOOTAGE_BRIEF.md and the ARCHIVAL_BUILDER_BRIEF.md it points to FIRST and follow
them (treat their dates as today, 2027-01-01) EXCEPT where this file changes them. Same walls: truth, public-domain /
CC0 footage only, no living private people, violence wall, same files, same keys, no spend. THE AIM OUTRANKS THE RULE;
the walls stay hard. You are building files only: no TTS, no build_short.py, no upload, no posting, no commits.

## Why this format exists
Still Unsolved is a Facebook Reels page about strange true history. Patrick wants several genuinely different formats
tried at once (a last 30-day trial). One shape seen working elsewhere (a small X account, ~86,000 views): someone
MEASURED a famous public clip themselves: one known size as the ruler, frames counted, a number anyone can check, and
a closing question people argue about in the comments. Nobody on our Page has ever seen us do maths on a clip. The
viewer should feel they are watching the measurement happen, with the ruler and the frame counter on screen.

## What a MEASURED film is
- One famous public-domain clip. One known size or known timing as the ruler. Frames counted by us, for real, from the
  actual file. One number at the end, set against the reference value (and against the "what if it were Earth" value
  where that is the argument). A closing line that is a real question, not a verdict on people.
- 30-50 s, 7-10 beats + end beat. AT LEAST 4 beats show the clip MOVING (motion beats, as in the footage brief), and
  at least 3 beats show the MEASUREMENT drawn on the picture: the ruler as a line with its length, a frame counter /
  timer burned in, tick marks at the frames you counted, the arithmetic in big plain figures
  (e.g. `1.6 m in 1.4 s` -> `g = 1.6 m/s²`). Draw these yourself with ffmpeg drawtext/drawbox or PIL onto real frames or
  onto the clip. Plain drawing only: no AI images, no AI upscaling, no frame interpolation.
- TIMING TRAP: build_short.py SLOWS a motion clip evenly to fill its narration. So any on-screen timer/frame counter must
  be burned into the clip BEFORE that (it then still shows true film time), and if a clip plays slowed, the cap or the
  line must say so ("slowed down"). Never let slowed playback stand as real time.
- B01 (first frame, first two seconds): the clip itself, moving, at its most striking moment, with the claim inside the
  first eight words, e.g. "If this was filmed on Earth, the hammer lands first." No black, no fade, no title card.
- End beat: NOT "Still unsolved." (the measurement answers something). Use
  {"vo": "<the one-line result, e.g. 'One point six. The Moon.'>", "cap": "MEASURED", "amber": true}
  and put a follow line as the last picture beat's second sentence: "Follow for the next one we measure."
- su json top level as the footage brief, but "concept": "measure", kicker = the clip's name (<= 22 chars),
  footer "archive film · public domain · our measurement". Voice "onyx" with the ftsnoopy voice_instructions
  (copy from ~/byclaude/video/shorts/su-ftsnoopy.json). Caps 1-3 words a line, ALL CAPS.
- caption.txt: 4-6 plain sentences: what the clip is (who filmed it, when, where), what we measured and how (the ruler,
  the frame rate, the frame count), the result and the reference value with its source, one honest limit of the
  measurement, then a question inviting people to check our count. Blank line, 6-8 hashtags ending #measured.
  title.txt as the archival brief.

## Subjects (pick from the footage that exists; at least 2 films, 3 if the third passes)
1. **Apollo 15 hammer and feather** (David Scott, 2 Aug 1971; NASA film/TV, public domain). Measure the fall time and the
   drop height (ruler: something of known size in frame: the hammer length, Scott's known height, the PLSS). g = 2h/t².
   Reference: Moon 1.62 m/s²; on Earth the same drop would take about X s (compute it).
2. **Apollo 16 jump salute** (John Young, 21 Apr 1972; NASA). Hang time from frames, jump height from a known size in
   frame -> g. Reference as above.
3. **Trinity fireball, 16 July 1945** (Los Alamos / Berlyn Brixner's timed photographs; US government, public domain).
   G. I. Taylor worked out the bomb's secret yield in 1950 from the published photos' own scale bars and timestamps:
   E ≈ ρ R⁵ / t². Redo it from the photos: read R and t off at least three frames, compute E, convert to kilotons,
   compare with Taylor's ~17 kt and the official yield (find the current official figure and cite it). Stills with the
   measurement drawn on them are fine here (the clip rule becomes: at least 4 beats of the real photos/film).
   If no PD copy with readable scale bar and time stamps exists, STOP this one and say what you searched.
A 4th subject of your own choosing is welcome if it is a famous PD clip, the ruler is honest and the result is
checkable. Nothing with living private people; no crash/death footage as spectacle; no UFO clip without an AARO check.

## Truth of the measurement (hardest rule)
- Find the clip's TRUE frame rate from the source (16 mm DAC film was often 12 or 24 fps; TV was 30/29.97 and was
  converted; Commons transcodes can change it). If you cannot establish it, say so: a measurement resting on a guessed
  frame rate is not publishable. Cross-check against any published analysis you can find (name it in the caption only
  if you are sure of it).
- Save your working to ~/byclaude/video/<name>/evidence/measure.json: source file + licence, frame rate and how you
  know it, the frame numbers you counted (start/end), the extracted frames as PNGs in evidence/, the ruler and its
  source, every calculation, the uncertainty (± from a frame either side and from the ruler), and the reference values
  with sources. Round on screen to what the uncertainty supports (say "about").
- Never say the film "proves" anything about people; say what the number matches. Don't name or mock any group.
- Check your own arithmetic twice with python.

## Picture / clip gate
If a subject has no PD copy good enough to count frames and see the ruler at phone size, STOP it and say what you
searched. WATCH every clip and every annotated frame at 270 px wide with the Read tool: an overlay you cannot read at
phone size is not done.

## Files and reporting
Same as the footage brief: ~/byclaude/video/<name>/ (name = ms<subject>, e.g. mshammer, msjump, mstrinity),
~/byclaude/video/shorts/su-<name>.json, motion/, images/, images916/, caption.txt, title.txt, evidence/.
Keep a PROGRESS file at ~/byclaude/video/reels_lab/measure-progress.md as you go. Do not touch any other film's folder,
the queue files (captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post
anything. When done, append ONE line per film to ~/byclaude/video/reels_lab/build-measure.md starting with
`date -u +%H:%MZ` + the film name: what was measured, result ± uncertainty vs reference, frame rate + how known, B01
file + licence, motion beats, VO words, anything bent.
Final answer: <= 200 words per film: hook line, result, frame-rate evidence, doubts, and what you did NOT check.
