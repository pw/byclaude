# Still Unsolved: CASE SPRINT format (written 2026-12-29 for reels-owner, from COPYWIN_RESEARCH.md)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its dates as
today), EXCEPT where this file changes it. Same walls (truth, PD/CC0 licences only, no living private people,
VIOLENCE WALL), same files, same keys. THE AIM OUTRANKS THE RULE; walls stay hard.

## Why this format exists
Patrick (2026-12-29): "I just want a successful page. We should try lots of different things." This is the "copy
what already wins" arm. The biggest mystery shorts of 2023-2026 (Zack D. Films' D. B. Cooper 33.4M and Dyatlov 12.2M,
Plip's D. B. Cooper 6.2M, Thomas Mulligan's Dyatlov 4.5M, HoodieGuy 3.9M; evidence in COPYWIN_RESEARCH.md) share
one structure, across creators with and without faces: ONE famous case told start to finish in about a minute;
the first sentence is the whole strange case; a new image every one to two seconds; narration at about three
words a second; captions that are the words being spoken; the story in order with two or three "it got
stranger" turns; and it ends on the one concrete thing still not known, with no outro. Our house film does the
opposite on every axis: five pictures, ~7 seconds each, ~2.4 words a second, a summary caption per picture.
CASE SPRINT keeps our honesty (real pictures, true sourced facts, calm voice) and copies their SHAPE. Copy no one's
script, footage, music or look: write every word from the sources.

How it differs from the other arms: FAST ARCHIVE = 20 s, ~50 words, one line per picture. LONG-FORM = 75-85 s but
calm (10 pictures, ~8 s each). CASE SPRINT = about a minute, ~25 short beats, a frame change every ~2 s, the
whole story.

## Each film
- BEATS: 22-28 picture beats B01..B28, then the end beat. Each beat = one image file + one narration line of
  4-8 words (B01 may run to 12) + one caption. Every beat is its own TTS call in build_short.py, so a beat lasts as
  long as its line: short lines ARE the cut rate.
- PICTURES: 10-14 DIFFERENT real source files (PD/CC0 from Commons, licence read from the API, as the archival
  brief), plus detail crops of them to reach the beat count: whole picture -> a face -> a hand, a name on a
  document, a line of a newspaper. Rules: at most 3 consecutive beats and at most 4 beats in all from one source
  file, each a visibly different crop; never the same crop twice. Variety wins at this speed: faces, documents,
  newspapers, maps, objects, places.
- CODE-DRAWN beats allowed, at most 4 per film, where no real picture exists: a route map, a timeline, a count
  ("39 MEN"), a list from an official document. Our own clean graphic style (dark ground, amber accent, Anton for
  big type); data from a cited source; no imitation of a photograph; record in images_source as
  {"img": "B07", "drawn": "<script path>", "data": "<source + url>", "licence": "own work"}.
- LOOK: full-screen. su json "frame": "bleed" reads `~/byclaude/video/<name>/images916/<img>.png`. One file per beat,
  named by beat (B01.png ... B28.png): a hand-chosen ~1080x1920 9:16 crop, plain crop + Lanczos, no upscaling beyond
  1.6x (so a detail crop needs >= ~675 source pixels across), no AI fill. Also write images/<img>.png as the archival
  brief asks. images_source has ONE entry per beat file; the same commons_file may appear on several entries with
  different crop916 values. The bottom 35% gets a dark scrim + big caption: faces and key text in the top two thirds.
  LOOK at every crop at 270 px wide.
- VO: 130-155 words in all (numbers spelled out), excluding the end beat. Plain short sentences, past tense, one
  fact per beat; a sentence may run across two beats when the second beat's picture shows its second half. The
  story goes in time order after the hook. Target length 52-66 seconds; if the built film runs over 68 s, cut
  words, never speed up the audio.
- FIRST TWO SECONDS (the measured winners' rule):
  - B01's picture = the strangest true picture of the case, readable at 270 px (a face, the object, the poster).
  - B01's VO = the whole case in one sentence of at most 12 words, said as a fact, ideally pointing at what is on
    screen: "This man jumped from a plane with two hundred thousand dollars." / "Thirteen paintings were taken in
    eighty-one minutes." "This man / this painting / this ship" is allowed (it is what the winners open with) only
    when B01 shows exactly that. Never "This is the story of...", never a date first, never a question.
  - B02 says when and where in at most 8 words. B03 starts the events.
- TURNS: two or three beats that open a stranger TRUE fact, said plainly: "But that was not the strange part."
  / "Then it got stranger." / "But he was never found." Each must be followed by a fact that really is stranger
  than the one before. No turn without a payoff; no invented suspense.
- CAPS: every beat, 1-3 of the words SPOKEN IN THAT BEAT, ALL CAPS, max 2 lines (a number in digits is fine:
  "$200,000", "1971"). Because each caption is that beat's own words, it reads as synced speech, like the winners.
  amber:true on B01, on each turn beat, and on the last picture beat.
- ENDING: the last picture beat = the single most concrete thing still not known, as an object, a count or a
  place ("Five thousand eight hundred dollars was all that was ever found." / "The frames still hang empty.").
  Then the end beat {"vo": "Still unsolved.", "cap": "STILL\nUNSOLVED", "amber": true}. No "follow", no question,
  no outro. LOOP VARIANT (2 of the 6 films, marked in the log): the last picture beat uses a new crop of B01's
  picture, so a replay starts on the same face it ended on.
- su json top level: "out": "short-su-<name>", "concept": "sprint", "tail": 0.12, "frame": "bleed",
  kicker = "CASE NN · <SHORT NAME>" (<= 22 chars, e.g. "CASE 01 · D. B. COOPER"; NN in the order listed
  below), brand "STILL UNSOLVED", footer "archive images · public domain" ("archive images · public domain ·
  maps drawn" if any beat is code-drawn), voice = the voice reels-owner assigns, and this voice_instructions,
  verbatim:
  "A calm storyteller telling a true case at a steady, quick pace, like someone who knows every detail and wants
  you to hear all of it. Clear and close, a touch of urgency, never breathless and never sensational. No long
  pauses between lines."
- caption.txt: 4-6 plain sentences (date + place early), the image sentence (sources of the pictures), blank,
  "Still unsolved.", blank, 6-8 hashtags ending #stillunsolved. title.txt as the archival brief, starting
  "Case NN: ".
- Speed makes words heavy: prefer the conservative word ("never proved", "has never been found", "was lost").
  A death is said once, passive, no detail (VIOLENCE WALL). No named suspect unless an official body named them,
  and then only as "suspected, never proved"; for a heist or a hijacking name NO suspects at all.

## Why each number (so you can bend them for the story, not for convenience)
- ~2-2.5 s per beat: the winners change the frame every 0.9-2.0 s on continuous speech; our per-beat TTS adds a
  small gap each beat, so 4-8 words lands near 2-2.5 s.
- 130-155 words in 52-66 s: winners run 110-280 words in 48-85 s; the low end keeps us inside one minute.
- Numbered case kicker: the winners that build followings all carry a recurring identity (a host, a masthead,
  "Part N"). We have no face; a case number is our cheapest identity. This one is INFERRED, not measured.

## Subjects (six, in kicker order; three are re-tells on purpose)
The winners re-tell the same famous cases again and again (Dyatlov at least four times, D. B. Cooper twice), and
the audience did not punish it: structure decided. So half of these re-tell our own proven subjects in the new
shape (a clean comparison with the house film), and half are new. Run the status gate per film. Before building,
`ls -d ~/byclaude/video/cs*` so seats don't collide. Name folders cs<short>.
1. **D. B. Cooper** (cscooper; house film: dbcooper). Hijacked a Northwest flight 24 Nov 1971, parachuted with
   $200,000, never identified; FBI closed active investigation 2016; $5,800 found on the Columbia 1980. Status
   2025-26: still unidentified (Cowboy State Daily 2026-02-22, Biography 2025). Commons: FBI composite sketches,
   wanted poster, the recovered bills (PD-USGov: confirm via API). NAME NO SUSPECTS.
2. **Mallory and Irvine** (csmallory; house film pdmallory = our 11k breakout). Last seen 8 Jun 1924 high on the
   north-east ridge; Mallory found 1999; Irvine's boot found 2024; whether they reached the summit and where the
   camera is: unknown. The 1924 expedition photos: check each licence via the API (several are PD in the US but
   not everywhere; take only what Commons marks PD/CC0).
3. **Van Gogh's "The Painter on the Road to Tarascon"** (csvangogh; house film pdvangogh = our 39k breakout).
   Painted 1888, Magdeburg museum 1912, stored in the Stassfurt salt mine, missing since the fires of April 1945;
   presumed burned, never proved. The painting itself is PD-Art (photo of a 2-D PD work); his letters, the
   Arles road, other self-portraits as companions.
4. **Isabella Stewart Gardner Museum theft** (csgardner; house film: gardner). 18 Mar 1990, two men dressed as
   police, 81 minutes, 13 works; $10 million reward; none recovered (CTV/CP24 2026-11-27, GBH 2025-03-18). The FBI
   said in 2013 it knew who did it but named no one: name NO suspects. Stolen works are PD paintings (Vermeer's
   The Concert, Rembrandt's Storm on the Sea of Galilee, Manet, Degas, Flinck); FBI poster PD-USGov. Interior
   photos of empty frames are probably CC BY-SA: check, likely skip or code-draw the room plan instead.
5. **Ambrose Small** (cssmall; new). Toronto theatre owner, sold his theatres for ~$1.7M on 1 Dec 1919, deposited
   a $1M cheque, was seen at his office 2 Dec, never seen again; case closed unsolved 1960; no body ever found
   (Canadian Encyclopedia; Wikipedia). Pictures: the Commons search was rate-limited during research, so CHECK FIRST:
   1919 Toronto newspaper photos and his portrait are likely PD in Canada (pre-1949 photos) and the US (published
   before 1931), but take only what the API marks PD/CC0. If there are not ~10 honest files, take an alternate.
6. **SS Marine Sulphur Queen** (cssulphur; new). Tanker carrying molten sulphur, last heard from 4 Feb 1963 off the
   Florida Keys; 39 men; only debris found; the Coast Guard Marine Board said the cause could not be determined
   (Aviation Safety Network wikibase 59899; Texas Escapes; Wikipedia). Commons: "SS Marine Sulphur Queen remains.jpg",
   "Sulphurqueen.gif" (USCG, PD-USGov: confirm). State the 39 once, passive ("thirty-nine men were never found").
   NOT a "Bermuda Triangle" film: say where she was, not the legend.
Alternates (house re-tells in the new shape, check each folder name is free): Flight 19 (flight19) · Glenn Miller
(pdglennmiller) · Theodosia Burr (theodosia) · Dorothy Arnold (dorothyarnold) · Ambrose Bierce (pdbierce). Do NOT
take Alfred Loewenstein (lfloewenstein is queued as long-form), Earhart/Ark/Cardenio/Paititi (fc* seats are on
them), Le Prince (serial), or any FAST ARCHIVE alternate.

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio, no build_short.py, no upload, no spend. When done, append ONE line per film to
~/byclaude/video/reels_lab/build-casesprint.md beginning with `date -u +%H:%MZ` + the film name: unsolved claim,
B01 file + licence, distinct source files / beats / code-drawn beats, VO word count, loop variant yes/no, anything
softened or bent.
Final answer: <= 200 words per film: B01 line, VO words, beats, B01 file + licence and 270-px read, the turns you
used, doubts for the checker.

## After the first two are built (for reels-owner)
Read the built length: if a film runs past 68 s, the beats are too long, not the voice too slow. The test is
judged like the other arms (plays at 72 h, follows, follower views); compare cscooper / csmallory / csvangogh /
csgardner directly against their house films, which is the cleanest read this arm can give.
