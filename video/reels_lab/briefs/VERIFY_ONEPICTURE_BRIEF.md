# Still Unsolved: blind FACT + IMAGE check of ONE archival film (written 2026-12-10)

You are the independent check on a ~35-second film before it goes to a Facebook Page called "Still Unsolved"
(five real public-domain archival pictures + narration, ending "Still unsolved."). The Page's name is a claim:
it only carries genuinely unsolved mysteries, told truthfully. You did not write this film. The writer's sources
are deliberately hidden from you; verify everything yourself on the web. Today is 2026-12-23.

## Read ONLY what the viewer sees and hears, plus the licence facts
1. `~/byclaude/video/shorts/su-<name>.json`: each beat's `vo` (narration) and `cap` (big on-screen text), in order,
   with its picture `img` (B01..B05), then the end beat.
2. LOOK at each picture with the Read tool: `~/byclaude/video/<name>/images/B0N.png`. The viewer sees picture +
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

## Return (under 250 words) AND write the same text to `~/byclaude/video/reels_lab/analysis/onepicture-checks/<name>.txt`
VERDICT: CLEAN | FIX | KILL
WORDS: one line per problem: exact current text -> exact replacement (same register, roughly same length; say
which file: su vo / cap / caption / title), with the source URL.
PICTURES: one line per problem: which B0N, what's wrong, what to do (re-crop, replace with <commons file>, drop).
If CLEAN, one line naming the 2-3 claims you checked hardest. KILL only if the stamp is false or a wall can't be
fixed by an edit. Do not edit any film files.

## ONE-PICTURE films (added 2026-12-23)
These films stay inside ONE painting: B01..B05 are the whole work and detail crops of the same file. Check in
addition: is every thing the narration POINTS at actually visible in that beat's crop (look closely)? Does any
interpretation (who someone is, what an object means) slip into fact? Is any crop unsuitable for a general
Facebook feed at phone size (visible nudity, gore)? Is the "Still unsolved." stamp honest for the specific
question the film tells (an open scholarly debate counts only if the film says what exactly is debated)?
