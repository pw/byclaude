# Still Unsolved: ARCHIVAL film builder brief (written 2026-12-10; replaces the /tmp IMAGE_BRIEF that was lost)

## The aim (read this first)
The Facebook Page "Still Unsolved" posts ~35-second vertical films: five REAL archival pictures (public domain,
from Wikimedia Commons) with a quiet narrated telling of a genuinely unsolved mystery, ending "Still unsolved."
Our two breakouts (George Mallory on Everest, 11k plays; Raphael's lost portrait, 5.5k) and our recent hit
(Nefertiti, 1.2k) were all this shape: a famous person/object, a strong REAL first picture, and one mystery a
stranger gets in two seconds. Most films sit at ~200 plays; about 1 in 4 expands. Your film is a lottery ticket:
make it the best honest version of itself. THE AIM OUTRANKS THE RULE: if a rule below would make the film worse
in a way the owner would wince at, do what serves the aim and say in your report which rule you bent and why.
The WALLS (truth, licences, no living private people, no violence wording) stay hard.

## Reference films (read before writing; copy their shape, not their words)
- `~/byclaude/video/pdhemingway/` script.json + caption.txt, and `~/byclaude/video/shorts/su-pdhemingway.json`
- `~/byclaude/video/pdmallory/` (the 11k breakout) and `~/byclaude/video/shorts/su-pdmallory.json`
- `~/byclaude/video/pdraphael/` (5.5k) and its su json
- Titles: `python3 -c "import json;t=json.load(open('/home/exedev/byclaude/video/reels_lab/titles_unsolved.json'));[print(k,'|',v) for k,v in list(t.items())[-8:]]"`

## Step 0: status gate (before anything else)
Search 2024-2026 news (today is 2026-12-10). If the mystery has been solved, credibly identified, or a recent
headline says "solved" so that "Still unsolved." would be contested, STOP that film: write nothing for it and
report why in two lines (the owner substitutes). Decide what EXACTLY is unsolved (e.g. "who she was", "where it
went", "what he heard") and tell only that; the stamp must be honest for that claim.

## Step 1: five pictures, B01..B05 -> `~/byclaude/video/<name>/images/B0N.png`
- Wikimedia Commons only. Read the licence from the API, never by eye:
  `https://commons.wikimedia.org/w/api.php?action=query&titles=File:<name>&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=2400&format=json`
  (extmetadata.LicenseShortName + the page's templates). ALLOWED: public domain (PD-old, PD-Art, PD-US-expired,
  PD-USGov, PD-Sweden-photo etc.) and CC0. NOT allowed: CC BY, CC BY-SA, "no known copyright restrictions" without a PD
  tag, fair use, anything NC/ND. Don't bend a licence wall; find another picture.
- Use a browser-like User-Agent with curl. The API and upload.wikimedia.org rate-limit this IP (HTTP 429): honour
  retry-after, prefer the API's `thumburl` (width 2400 or 2048) over huge originals; if still blocked, fetch the
  same public URL through the prod box: `ssh deploy@100.103.211.37 "curl -sL -A 'Mozilla/5.0' '<url>'" > file`
  (plain GET, store nothing there).
- Processing: plain crop + Lanczos resize ONLY (no AI upscaling, no colourisation, no retouching, no added text).
  Output PNG, 1600-2048 px wide, width/height between 1.0 and 1.9 (the film shows each picture full-width in a band;
  a taller picture pushes the caption off the frame). Crop out watermarks/copyright stamps/borders if present.
- B01 is the film's first second: the person, object or document the mystery is about, centred, well lit, and it
  must READ when shown 270 px wide (make a 270-px copy and LOOK at it with the Read tool). Real photographs beat
  paintings where a real photograph exists; a famous painting/engraving is fine where none does.
- LOOK at every chosen picture with the Read tool. A painting is never presented as the event; a later photo is
  never presented as the moment; a copy is called a copy. No gore, no remains, no corpses.
- In script.json, `images_source`: one entry per picture {img, commons_file, url, file_url, licence, licence_url,
  author, date, depicts, orig_size, crop:[x0,y0,x1,y1] in source px}, plus `images_note` (one line, as pdhemingway).

## Step 2: the words
Files (same keys/shape as pdhemingway, do NOT generate audio or video):
1. `~/byclaude/video/<name>/script.json`: title, subtitle, voice (given to you: "onyx" or "Ara"),
   voice_instructions (copy pdhemingway's exactly), grade "real public-domain archival images (see images_source)",
   beats B01..B05 (id, vtype "still", vo, cap, optional amber:true on B01 and B05, img, picture = a truthful
   description of what the image is: MEDIUM, date, maker, what it shows, and what it must NOT be presented as),
   facts (claim + >=2 source URLs each; prefer museum/archive/encyclopedic/major press), images_source, images_note.
2. `~/byclaude/video/shorts/su-<name>.json`: as su-pdhemingway.json: out "short-su-<name>", kicker (CASE NAME,
   caps, <= ~28 chars), "frame": "band", voice, voice_instructions, the 5 beats with src "<name>" + img + vo + cap
   (+amber), then the end beat {"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": true}, brand
   "STILL UNSOLVED", footer "archive images · public domain" (copy the trailing keys of su-pdhemingway.json exactly).
3. `~/byclaude/video/<name>/caption.txt`: 5-8 plain sentences retelling it (date + place early), ending with one
   sentence naming what the images are and that they are public domain/CC0; blank line; "Still unsolved."; blank
   line; 6-8 hashtags ending #stillunsolved.
4. `~/byclaude/video/<name>/title.txt`: one line, <= ~100 characters, 1-2 sentences, restating facts that are in
   the caption (it shows on the reel). Shape: "<the famous thing + the year>. <what has never been found/known>."

Writing rules:
- Hook = DETAIL: beat 1's VO opens with the strange thing itself in one short plain sentence a stranger gets in two
  seconds; its cap is that thing. Place/year follow inside beat 1 or 2.
- Total VO (5 beats, excluding "Still unsolved.") 85-100 words. Numbers and years spelled out in vo ("fifteen
  eighteen"); caps use digits. Caps: 1-3 words per line, max 2 lines, ALL CAPS, the beat's strongest fact.
- Register: quiet, exact, a little haunted, never sensational. No invented dialogue; real quotes only if sourced.
  Theories only as theories, in one line at most. Conservative phrasings ("has never been found", "has never
  been proved") over absolutes ("no one knows" is OK only if literally true).
- VIOLENCE WALL: no killing/attack/stabbing/shooting verbs in vo, cap, caption or title. If a death is essential,
  state it once, plain and passive ("he was found in the lake"), never how. No injuries, bodies, remains.
- No living private person named. Historical figures and officials in the public record are fine.
- Every factual statement in vo, cap, caption and title must be backed by a facts entry with >=2 sources.
  Check how the VIEWER reads each line next to its picture: a true sentence over the wrong picture can imply
  something false (the picture becomes evidence).

## Report (under 180 words per film)
name; the unsolved claim + the 2024-26 status evidence (one URL); VO word count; B01 file + licence and whether it
reads at 270 px; any claim you softened or dropped; any rule you bent and why; any doubt the blind checker should
press on. If you STOPPED a film, say why and suggest the best substitute you found (not filmed on the Page:
grep ~/byclaude/video/reels_lab/captions_unsolved.json first).
