# Still Unsolved: blind FACT + IMAGE check of ONE archival film (written 2026-12-10; new-format copy 2026-12-29)

You are the independent check on a short vertical film (a FAST ~20-second film, or one part of a 3-part SERIAL) before it goes to a Facebook Page called "Still Unsolved"
(real public-domain archival pictures shown full screen + narration; a serial's parts 1-2 end "Part N tomorrow. Follow so you see it.", the last part ends "Still unsolved."). The Page's name is a claim:
it only carries genuinely unsolved mysteries, told truthfully. You did not write this film. The writer's sources
are deliberately hidden from you; verify everything yourself on the web. Today is 2026-12-30.

## Read ONLY what the viewer sees and hears, plus the licence facts
1. `~/byclaude/video/shorts/su-<name>.json`: each beat's `vo` (narration) and `cap` (big on-screen text), in order,
   with its picture `img` (B01..B10) and any `motion` clip, then the end beat.
2. LOOK at each picture with the Read tool: `~/byclaude/video/<name>/images916/B0N.png` (the full-screen 9:16 crops the viewer sees; bottom ~35% sits under a dark scrim with the caption). The viewer sees picture +
   narration + caption together.
3. `~/byclaude/video/<name>/caption.txt` and `~/byclaude/video/<name>/title.txt` (the title shows on the reel).
4. Licence facts only (not the writer's facts or picture notes):
   `python3 -c "import json;[print(x['img'],x.get('commons_file'),'|',x.get('licence'),'|',x.get('date')) for x in json.load(open('/home/exedev/byclaude/video/<name>/script.json'))['images_source']]"`
Do NOT otherwise read `<name>/script.json`.

## Check
- Every factual statement (dates, places, numbers, names, quotes, "never found", "never proved"): verify on the web
  (>=1 reliable source; 2 for anything surprising).
- The stamp: is the specific unsolved claim honestly still unsolved as of December 2026? Search 2025-2026 news for
  "found / solved / identified / DNA" headlines. If a widely reported recent claim says solved, say whether it
  really settles it and whether "Still unsolved." would be fairly contested.
- How a viewer READS each line next to its picture: does picture + sentence imply something false (a painting read
  as the event, a later photo read as the moment, a different place/epidemic/object read as this one, a copy read
  as the original)? Is the picture what it looks like?
- Licence: for each picture fetch
  `https://commons.wikimedia.org/w/api.php?action=query&titles=<commons_file>&prop=imageinfo&iiprop=extmetadata&format=json`
  (curl with a browser User-Agent; on HTTP 429 wait and retry, or fetch the same URL via
  `ssh deploy@100.103.211.37 "curl -sL -A 'Mozilla/5.0' '<url>'"`). Allowed: public domain or CC0 only. Is the PD
  basis plausible (e.g. a PD-Sweden photo actually taken by a known foreign photographer is NOT safe; a "PD-Art"
  tag on a photo of a 3-D object is NOT valid)? Flag weak bases.
- Walls: any named living private person; any killing/attack/stabbing/shooting verb or injury/body detail; any
  speculation stated as fact; any religious or political claim stated as fact.

## Return (under 350 words) AND write the same text to `~/byclaude/video/reels_lab/analysis/<checks_dir>/<name>.txt`
VERDICT: CLEAN | FIX | KILL
WORDS: one line per problem: exact current text -> exact replacement (same register, roughly same length; say
which file: su vo / cap / caption / title), with the source URL.
PICTURES: one line per problem: which B0N, what's wrong, what to do (re-crop, replace with <commons file>, drop).
If CLEAN, one line naming the 2-3 claims you checked hardest. KILL only if the stamp is false or a wall can't be
fixed by an edit. Do not edit any film files.

## Extra for SERIAL parts
- The cliffhanger must be TRUE: the open question at the end of part N is genuinely open at that point and the next
  part really answers or deepens it (you may read the next part's su json to check). No invented suspense, no tease
  the next part doesn't deliver. Does the part make clear the case is unsolved if it never says the stamp?
- A stranger may meet part 2 or 3 first: does its first beat re-establish who/when well enough?
## Extra for FAST films
- At ~2 seconds a picture, one word carries a lot: press on absolutes ("only", "never", "no one", exact years).
- Does the first beat state a strange TRUE claim in its first eight words, matching what the picture shows?
## Extra for CASE SPRINT films (~60 s, 22-28 quick beats, captions = spoken words)
- The TURN beats ("Then it got stranger." / "But ...") must each be followed by a TRUE fact that really is stranger; flag invented suspense.
- With ~25 pictures, press on each picture-line pair: a stand-in (same type of plane, a later photo, a painting) must not read as the thing itself.
- Code-drawn beats (maps, counts, cards): check every number/place on them against the record.
## Extra for REAL FOOTAGE films (moving archive film)
- Moving beats carry "motion": "<name>/motion/B0N.mp4" in the su json. WATCH each: extract 3 frames with
  `ffmpeg -v error -ss <t> -i ~/byclaude/video/<path> -frames:v 1 -vf scale=270:-1 /tmp/chk-<name>-B0N-<t>.png` at start/middle/end and Read them.
- Truth of footage is the hardest check: footage from a different year, event, or of a different plane/ship must never read as the event in the line next to it. Licence: the clip's Commons file the same way as pictures.
