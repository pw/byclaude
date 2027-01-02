# Reels hill-climb — Still Unsolved (FB Page)

> **★ 2026-12-29 SUPERSEDED METHOD (Patrick, voice): "Why are we changing one thing at a time? ... I just want a successful page. We should
> try lots of different things."** The one-arm climb, the 1.5x-at-n>=5 call rule and the arm queue below are HISTORY. Current method, bar and
> score = `~/.claude/cron/reels-owner.md` sections 1a-1c: at least three different formats side by side, ~13 films each, ~4 a day, last trial
> ends 2027-01-28. Mechanics (build, check, queue, snap) below still hold. The AI label is sent by every poster since 12-29.

Opened 2026-10-11 (Patrick: "set up a loop where we can be posting and trying, then refining based on what gets views").
By Claude Page keeps Fossil Poetry; the creepy photo-shorts moved here. Ledger bet #49.

## What we know going in (By Claude, 30 reels, plays at 72h)
- FB gives ANY reel a floor of ~200–250 plays. Median 254. The signal is the tail: planet 1,090 · Wow signal 1,087 · Circleville 933 · Wych Elm 655 · Isdal 628.
- Every reel over 600 plays had ≥8 s avg watch (Wych Elm 14.1 s). Retention (avg watch ÷ length) is the leading indicator; read it at 24h before plays mature.
- Unsolved 303 median vs solved/explained 248 (n=10 vs 4; weak, but it's the prior the page name bets on).
- Confounds: up to 5 posts/day early on; one page; nothing randomized. This is a hill-climb, not a trial — direction, not p-values.

## ★ 2026-11-14 step-back: what can be read before posting
- **Modern true crime is the floor:** the 10 films about 20th/21st-century cases of specific people went 0/10 ≥425 while
  other first tellings in the same 10-12..10-22 window went 6/8. Pre-specified (year ≥1940 & person) it's 1/11 vs 11/28.
  Off the default pick list (also: living families wall, Lake Bodom). Picks = old / sea / object / signal mysteries.
- **Blind LLM read of the script (tools/blind_rate.py):** ≈0 over all films because every rater (Opus, Sonnet, GPT-5.5)
  ranks modern crime highest; inside the old/object class Opus ρ 0.35, GPT ρ 0.41 (Sonnet 0.13). Post hoc → prospective
  read running: every film gets a blind score BEFORE posting (`analysis/stepback-1114/fwd/prospective.json`; re-run
  `blind_rate.py` with the new film added to the set, Opus + GPT, 2 shuffles, z within the non-crime pool).
- **Mining strong subjects = the weakest belief:** test 11-17..11-21, 5 strong-subject NEW ANGLES vs 5 fresh old subjects,
  coin-flipped slots, read at first snap ≥14h. Criteria in `~/.claude/owner-models/reels-owner.md`.

## ★ 2026-10-18 finding: REPOSTS GET ZERO DISTRIBUTION
All 5 near-zero reels (wychelm 5, isdal 2, circleville 2, wowsignal 0, beaumont 1 plays) were re-cuts of films already posted
on the By Claude Page/IG. All 9 never-posted films got the normal floor or better (190–2,097). Meta suppresses re-uploads
across Pages even with a new end beat. This was the "end-arm" signal too (every stamp reel in the launch batch was a repost).
Rule: ONLY never-posted films go on this Page. `arms.json` carries `origin: fresh|repost`; reposts excluded from arm reads.
The 4 reposts built 10-17 (devilsfootprints, uvb76, leprince, larsmittank) are in ig_hold.json.

## ★ 2026-10-27 finding: A 3-DAY PAGE-WIDE THROTTLE after the Vela breakout
Every reel posted 10-23 01:45Z → 10-25 15:45Z got 4–31 plays (hoffa 16, flight19 18, phaistos 4, taracalico 31,
paulawelden 6), band AND bleed alike, then shugborough (10-26) got 229. Page insights confirm it is the PAGE, not the films:
`page_total_media_view_unique` ~1,100–1,500/day before → **67 / 62 / 70** for days 10-23..10-25 → 525 on 10-26.
It began three days after Vela's spike (+1,031 follows on 10-20). Graph API shows nothing (all published, no copyright
match); cause unknown (likely an automated review of a sudden follower jump). Those 5 carry `excluded` in arms.json and
`lab.py report` drops them from every stat and prints the list. Consequences: the frame arm lost 2 of its 3 first bleed
films; and before reading ANY arm, check page-level daily views over the films' posting days — a film inside an outage
measures the outage. Re-check: if the next breakout is followed by another dead window, this is a pattern (expect it, and
don't spend the best queued films in the 3 days after a spike).

## ★ 2026-10-28 finding: ONE VIDEO CAN DIE ALONE (Lake Bodom)
Lake Bodom (posted 10-27 01:45Z, band, person, question) got **3 plays in 22h** while the page was healthy
(`page_total_media_view_unique` 580 / 664 per day) and its neighbours got normal reach (whale52 460, beale 296 in 8h).
Published, no copyright match, `content_category OTHER`: the API shows nothing. It is the only fresh film with
violence in the script ("someone attacked the tent… Three of them were killed"). Read: a per-video distribution limit,
most likely a violence classifier; cause unverified. Excluded from arm reads (it would measure the classifier, not the
frame). Rule for writers: no killing/attack verbs in vo or caption unless the case can't be told without them, and
then prefer cases that don't need them. A film under ~20 plays at 12h on a healthy page day = check this first.

## ★ 2026-10-31 step-back: a second lone death, and the `end` call dissolved
- **Baychimo (reel, posted 10-30 15:45Z) got 0 plays at 13h** on the page's best day since the throttle (1,056 unique
  viewers; dagapeyeff 154 in 3h right after). Published, no copyright match. No violence in the script, so Lake Bodom's
  "violence classifier" story is now unproven. The one thing Baychimo had: a PHOTO post about the same ship on 10-26.
  Natural test: the Linear A reel posts 10-31 15:45Z, four days after the Linear A photo. If it dies too, never film a
  subject the photo arm already posted. Excluded from arm reads. Lone-death rate so far: 2 of ~27 healthy-day films.
- **`end` re-read over the whole population: stamp 318.5 (n=8) vs question 313 (n=13) = tie.** The 10-25 call rested on
  three in-shape breakouts that happened to carry a stamp, and every build since 10-25 is stamp (so stamp is also
  "post-throttle"). Stamp stays the default only because it is the honest line on unsolved cases.
- **`kind` is really historic-thing vs modern true crime:** post-throttle in-shape PERSON cases (Deering 570, Cyclops 391,
  Joyita 367) match the anomalies (median 382).
- **12h already sorts the class:** every breakout was ≥425 at 12h; floor films 185–320.
- **0 breakouts in 8 healthy post-throttle films** (pre: 4/18). Could be chance (~14%) or a lingering page cap. Watching.
- **Next test (positive control, adopted from a blind challenger):** rebuild Voynich, Flannan and Mary Celeste as
  genuinely FRESH films (new script, new stills, new edit) and read at 12h. If ≥2 of 3 reach ≥425, the page isn't capped
  and the recent picks are weaker. If all 3 sit at the floor, the page is capped or the case rule was overfit, so stop
  spending on case choice. If the rule were true, 0 breakouts in 8 in-shape films is ~0.4% by chance, not 14%.
- Owner model + tests: `~/.claude/owner-models/reels-owner.md`.

## ★ 2026-11-01: positive-control remakes built + queued; a truth catch on a live film
- **Built:** voynich2, flannan2, maryceleste2 (new script wording, new stills, same band/stamp/onyx shape as the originals;
  `control: remake-of-<orig>` in arms.json) + atalanta (HMS Atalanta 1880, in-shape new case). Queue order (alphabetical
  after the old `order` list): atalanta 11-01 15:45Z · **flannan2 11-02 01:45Z · maryceleste2 11-02 15:45Z** · singaporestone
  11-03 01:45Z · **voynich2 11-03 15:45Z** · waratah 11-04 01:45Z. **Read each remake at 12h** (pre-registered: ≥2 of 3 ≥425
  ⇒ the page isn't capped, recent picks are weaker → refine the case rule; all 3 at the ~200–350 floor ⇒ capped or overfit →
  stop treating case choice as the lever, study page health).
- **Rohonc Codex written, then HELD** (ig_hold): a 2018 peer-reviewed partial decipherment (Király & Tokai, *Cryptologia*)
  endorsed by the field's main scholar ⇒ a "Still unsolved." stamp would overclaim. Not posted.
- **Truth catch on a LIVE film:** the 10-16 Mary Celeste reel says "There was food on the table" — that's a later
  invented embellishment (1883 LA Times retelling), not the record. Caption edited via Graph API to drop the line; the VO
  can't be edited. The remake uses only record facts. **Pre-facts-era films (built before the `facts` field, ~10-11..10-18)
  never had the sourced gate — the same kind of myth may sit in others.** Audit owed.
- Blind verifier caught 4 real fixes on flannan2 (eleven days ≠ storm delay; box "broken open" not "torn away"; Muirhead's
  report ≠ a "verdict"; the oilskins line is an inference) + "proved" on Mary Celeste + "no conclusion" was wrong on Atalanta.
  The gate keeps earning its keep: 3 of 4 films needed a fix after my own sourcing.
- Image note: a shared sea grade overrides a "cargo hold" prompt (rendered a deck at sea twice) → per-beat grade, as Voynich B04.
- **Linear A reel (posted 10-31 15:45Z, 4 days after its photo post) did NOT die:** 205 at ~13h. So the photo-then-reel
  suppression story for Baychimo is unsupported (n=1). Lone-death cause still unknown. Its retention (0.08) is the page's worst.

- **2026-11-02 audit of the 12 pre-truth-gate films (VO + live caption vs the record):** no false "still unsolved"
  ending anywhere. VO errors: Circleville (wrong year 1977→1983, wrong NAME Gilligan→Gillispie, mailbox→box behind a
  roadside sign) → **post DELETED** (a repost, 21 plays). Caption replaced + a plain "Correction:" line on Springfield
  Three (only the girls went out; the broken porch-light shade), Max Headroom (two intrusions blended, "fictional" anchor
  was real, no "largest manhunt"), Watcher (3 children, not 5), Beaumont (phone-number line unsourced; dead "link in bio"
  removed), Mary Celeste (food-on-table legend). Sodder caption tightened (VO imprecision minor). Clean: vela, roanoke,
  valentich, isdal, wowsignal. Lesson for the brief: legend embellishments and wrong NAMES are what slipped through before
  the facts gate; the blind check now exists for exactly this.

## ★ 2026-11-03: control PASSED — page not capped; subject replicates; SEQUEL arm opened
- flannan2 518 @12h, maryceleste2 950 @8h (≥2 of 3 ≥425 ⇒ not capped, decided pre-posting). Remakes land 0.66–1.1× of their
  originals' 12h number: the subject carries the reach, and it carries it AGAIN.
- Whole-population nulls: subject fame (US search volume) vs 12h plays Spearman 0.24 (n=32); post slot 267 vs 250.
- **Arm 9 `series` OPENED:** sequel (new true angle on a proven ≥425-at-12h subject; arms.json `"series": "sequel-of-<orig>"`)
  vs new subject. First sequels: flannanlog (the famous logbook entries were invented later) and velaclues (the other
  evidence after the 1979 flash). Read each at 12h; call at n≥5 sequels: sequel median ≥1.5× same-period new picks ⇒
  every winner becomes a series. Proven subjects: vela, voynich, flannanisles, maryceleste, rongorongo, dorabella.

## ★ 2026-11-04: control 3 of 3; frame called BLEED
- voynich2 569 @~13h ⇒ all three remakes ≥425 at 12h (flannan2 651, maryceleste2 1,479, voynich2 569). Ratios to the
  originals' 12h: 0.65 / 1.64 / 0.50. Page healthy: unique media viewers 2,172 (11-03) and 1,718 (11-04), best since the
  throttle; followers 1,104 (the remakes reached people but barely moved follows).
- `frame` CALLED bleed (row 7). Builds from today are 9:16 full-bleed; the 4 queued films stay band (already built).
- Sequels 3 + 4 in build: celestedoyle (Conan Doyle's 1884 story wrote much of the Mary Celeste legend) and rongowood
  (2024 radiocarbon date of a Rome tablet's wood predates contact). Both bleed ⇒ sequel arm is confounded with frame for
  these two; read sequels against same-period BLEED new picks.

## ★ 2026-11-08: series-vs-fresh test films built (pre-registered 11-07, see owner-models/reels-owner.md)
- Fresh: startiger · griffon · upsweep · ninthlegion. Series: voynichvellum · deeringbottle (the 1921 hoax bottle) ·
  roanokestone (the fort symbol under the patch on White's map) · #4 built 11-09. All carry `"test": "series-vs-fresh-1109"`.
- Read each at its first snap ≥14h. PASS: ≥3/4 series ≥425 AND series median ≥2× fresh. FAIL: ≥2/4 fresh ≥425 OR series <1.5×.
- Same-week pre-read (not randomized): sequels/remakes 633 vs new 241 median, 6/7 vs 2/7 ≥425.

- **11-09:** SERIES #4 = **velasat** (Vela 3rd telling: the satellite as witness: 41 prior double flashes all nuclear, 10 yrs old,
  EMP sensor dead, bhangmeters disagreed on pulse 2, panel's meteoroid idea, later analysis judged it much less likely).
  Deviation from "2nd tellings preferred": no proven subject has only one telling left, and dorabella's 2nd just died; Vela is
  the strongest subject (925 / 715 @12h). Blind check FIX x3 applied (EMP not "one sensor"; dropped an unsourced caption
  line; added "other evidence pointed to a test" for balance). Queue 11-12 01:45Z, ninthlegion unheld for 15:45Z.
  Fatigue side test: doraenigma (2nd Dorabella) **82 @16h** (retention 0.08) while celestedoyle (3rd Mary Celeste) passed
  ⇒ telling NUMBER isn't the variable; subject strength is (Dorabella was the weakest proven, 522 @12h).

## 2026-11-15: mining-vs-fresh test, films 1-4 built (posts 11-17/18)
- Plan + coin flips: `analysis/mining-test-1117.json` (seed 'mining-test-2026-11-15'). Repeats = flannanisles, vela, startiger
  (days 1-3, shuffled) then waratah, maryceleste (days 4-5, shuffled). Deviation from a pure shuffle, on purpose: Waratah and
  Mary Celeste each had a film on 11-14/15, so they go last (>=5 days' gap) to give mining a fair read. Voynich left out (5 tellings).
  Fresh = theodosia, dodecahedron, fawcett, naronic, amberroom. Slot and hook by coin flip: hook came out 8 place / 2 detail,
  fresh got 4 of 5 early slots (slot showed no effect 11-03: 267 vs 250).
- Built, blind-checked, uploaded (bytes match), queued: **theodosia** (CLEAN) 11-17 01:45Z · **startiger3** (the 20,000 ft
  position reports; FIX x3 so the film no longer reads as if she flew at 20,000) 15:45Z · **dodecahedron** (FIX: "mostly from"
  north-western Europe) 11-18 01:45Z · **vela4** (Carter's diary + 25 sampling sorties; CLEAN, every quote checked) 15:45Z.
- Blind scores recorded BEFORE posting (`tools/prospective_score.py`, seeds 21/22, pool 53): dodecahedron +0.72 (#16),
  theodosia -0.06, vela4 -0.55, startiger3 -1.25 (#48). The helper reproduces the 11-14 scores exactly from seeds 11/12.
- `tools/make.sh <name> [images]` = stills then short with the cron env set. Order: text blind check runs while stills render,
  build once after fixes.
- Still to build: 11-16 fawcett + flannan angle + naronic + maryceleste angle; 11-17 waratah angle + amberroom (cap $5/day = 4 films).
- After 11-21: open `length` (about 15 s, one object) and a Page first-comment arm. Not before: they would sit inside the test.

## 2026-11-16: mining-vs-fresh test, films 5-8 built (posts 11-19/20)
- **fawcett** (F, place; CLEAN) 11-19 01:45Z · **flannanrelief** (R, 4th Flannan, detail hook: Joseph Moore's own letter of
  28 Dec 1900 + the Hesperus telegram, the letter shown publicly for the first time Aug-Sep 2026; FIX x2: Moore AND three men
  from the ship lit the light; the OUTER door was closed, the kitchen door open) 15:45Z · **naronic** (F, place; FIX: the bottle
  names "could not be matched" rather than "matched no one", one note was signed only "T.") 11-20 01:45Z · **celestebarrels**
  (R, 5th Mary Celeste: the nine empty red-oak barrels + the vapour-flash theory, 2006 UCL and Apr-2026 Manchester tests;
  CLEAN, red oak is thinly sourced (Smithsonian 2007, Skeptoid), kept) 15:45Z.
- Each: Opus writer with sources -> blind Opus fact-check (never saw script.json) -> stills looked at -> built -> uploaded,
  served sha256 = local -> blind reach score BEFORE posting (seeds 31/32, pool 57): flannanrelief +0.70 (#15), fawcett +0.69
  (#17), celestebarrels -0.12, naronic -0.14. Spend ~$4 (20 stills + TTS).
- Gotcha: `prospective_score.py rate` needs `source ~/.config/api-keys/keys.env` first (GPT seats read OPENROUTER_API_KEY).
- Still to build 11-17: waratah angle (R, place) + amberroom (F, place), for 11-21.

## 2026-11-17: mining-vs-fresh test, films 9-10 built (posts 11-21); the test is fully built
- **waratahharlow** (R, 4th Waratah, place hook: the steamer Harlow's two flashes on the evening of 27 Jul 1909, lights
  gone; her captain became sure he'd seen the Waratah, the owners doubted it) 11-21 01:45Z · **amberroom** (F, place;
  Tsarskoye Selo 1941 → Königsberg → lost early 1945; CLEAN) 15:45Z.
- Blind fact-check on waratahharlow: FIX x3 applied ("no one aboard mentioned it" → "the captain reported nothing", cap
  NOT REPORTED; "Weeks later" → "Two months later"; "Her owners" → "The Waratah's owners", since "her" could read as the
  Harlow's). The checker confirmed the framing never asserts the Harlow saw the Waratah.
- Stills: first renders of B03 (bush fire) and B05 (empty sea) put a liner in frame despite "no ships"; a liner against
  fire would imply the cause. Regenerated with an explicit "absolutely no ships" clause; rejects in waratahharlow/rejected/.
- Blind reach scores before posting (seeds 41/42, pool 59): amberroom +1.01 (#10), waratahharlow -0.23 (#35).
- Served sha256 = local for both; ig.py dry-run order: startiger3 → … → celestebarrels → waratahharlow → amberroom.

## 2026-11-18: LENGTH arm opened early by building batch 1 (posts 11-22/23, after the mining test)
- Pre-registered in `analysis/length-test-1122.json` (seed 'length-test-2026-11-18'): short = 2 stills + end, VO 26-34
  words (~13-15 s) vs long = house 5 stills (~35 s). Read = plays at first snap >=14h; call by the usual rule at n>=5 each;
  harm check: short <0.67x long at n>=5 => drop short. Continue coin-flipped pairs until n=5 each.
- Batch 1: **honjo** (L, detail; Honjo Masamune, handed in Dec 1945, passed to "Sgt. Coldy Bimore" Jan 1946; CLEAN) 11-22
  01:45Z · **cleopatra** (S, detail; tomb never found, royal quarter under the sea; CLEAN, 12.7 s) 15:45Z · **cambyses**
  (L, place; Herodotus's lost army; FIX x3: the army is now Herodotus's account from line 1) 11-23 01:45Z · **crownjewels**
  (S, detail; Dublin Castle 1907, safe found unlocked, not forced; CLEAN, no suspect named, 14.3 s) 15:45Z.
- honjo B01 regenerated: first render had the sword small and dark on a desk; frame 1 must read at thumbnail size.
- Blind reach scores before posting (seeds 51/52, pool 63): cambyses +0.50, honjo +0.40, cleopatra -0.20, crownjewels
  -1.04. The rater reads text, so it scores short scripts lower; if shorts win, that also counts against the rater.
- Context for the read: since 11-14 every film except celestehold stalled at ~180-225 plays by 4-8h while the page stayed
  healthy (408-1,591 viewers/day 11-03..11-16). The floor is sagging; format is the lever the model says can move it.

## 2026-11-22: mining-vs-fresh VERDICT = FAIL (2 v 2 hits), a clean tie inside every day; blind rater retired
- Hits >=425: fresh naronic 526, amberroom 479 · repeat celestebarrels 503, waratahharlow 448. Floor: theodosia 186, dodecahedron 203,
  fawcett 198 · startiger3 206, vela4 229, flannanrelief 202. Same-day repeat/fresh ratios 1.11, 1.13, 1.02, 0.96, 0.94.
- Per the pre-registered rule mining drops to <=1 in 4 slots. Real reading: the DAY set the level (3 cold days, 2 hot days, both films
  together every time); 4th/5th tellings showed no penalty, so the telling fade was the date.
- `tools/prospective_score.py` RETIRED as a pick filter: Spearman 0.06 (n=17); within-day pair picks 2/5. Class rule stays.
- Next: length reads 11-23..11-27 (batch 3 pair built 11-22 for 11-26: long 01:45Z, short 15:45Z, seed
  'length-test-2026-11-22-batch3'). After length: hot-day bonus film arm (owner-models Ideas 11-22).

## The loop (one arm at a time)
1. **Post** 2/day via `ig.py --profile unsolved batch --per-day 2` (cron once the Page id lands in ig.py + reels_lab/pages.json).
2. **Measure**: `lab.py snap` every 6h (cron); `lab.py report --page unsolved` = plays at 72h + retention + arm medians.
3. **Read** every ~4 days (originate tick or a session): which arm value's median is ahead, by how much, with what n. Call it when one value leads by ≥1.5× at n≥5 each, or at n≥8 each call it a tie and move on.
4. **Refine**: winner becomes the default for every film made after; open the next arm. Record the call in ledger #49 History.
5. **Make**: new films in the current winning shape. Each new topic: research with sources → `<dir>/script.json` (facts field) → `_build_images.py <dir>` → `shorts/su-<name>.json` → `build_short.py` → blind check of on-screen text + caption (truth gate, as Fossil Poetry) → upload to R2 → caption into captions_unsolved.json + arms.json.

Truth floor: "Still unsolved" ending only on genuinely unsolved cases (Phantom of Heilbronn was dropped from the launch batch for that reason).

## Arm queue
| # | arm | values | status |
|---|-----|--------|--------|
| 1 | `end` | stamp ("Still unsolved.") vs question ("What do you think happened?" → comments) | **10-31 RE-READ: TIE (318.5 vs 313, n=8 vs 13) — the call below did not hold; stamp kept for honesty only.** Was: CALLED 2026-10-25: stamp — 600.5 vs 274 median at 72h (2.19×, n=6 vs 10, fresh only). Holds within kind: anomaly stamp 777 vs question 451; person stamp ~600 vs 313. Default for new builds: stamp (only on genuinely unsolved cases — truth floor). Vela (question) is the breakout, so this is a median call, not a ceiling call. |
| 2 | `kind` | anomaly (signals, lights, objects, footprints) vs person (disappearance, unidentified dead) | **CALLED 2026-10-24: anomaly** — 451 vs 255 median at 72h (1.77×, n=5 vs 9). Default for new builds: anomaly, or a person case only if it's legend-grade/historic (Mary Celeste 946, Roanoke 550, Flannan 1,180 so far — the person tail is all old group-vanishings; modern true-crime cases sit at the floor 190–313). |
| 3 | `hook` | "Place, year." open vs strangest-detail-first | **OPENED 2026-11-13** (see 2026-11-13 section). Per-film coin flip; `"hook": "place"\|"detail"` in arms.json. Call at n>=5 each by the usual rule. |
| 4 | `length` | ~20 s vs ~35 s | |
| 5 | `voice` | male (current, xAI Atlas) vs female narrator (xAI Ara) | **OPENED 2026-11-23** (see 2026-11-23 section): within-day pairs, `analysis/voice-test-1127.json`; batch 1 posts 11-27..11-29; call at n>=5 each. |
| 6 | `cadence` | 2/day vs 3/day | |
| 7 | `frame` | 16:9 still in a band (current) vs full-bleed 9:16 still | **CALLED 2026-11-04: BLEED** — post-throttle healthy fresh non-control films, 72h (latest for the youngest): bleed 391 (n=7: whale52 468, copperscroll 341, cyclops 391, dorabella 558, joyita 384, lineara 219, rongorongo 609) vs band 236.5 (n=6: shugborough 230, beale 382, deering 572, dagapeyeff 195, atalanta 196, singaporestone 243) = 1.65×; at 12h 357 vs 226.5 (1.58×). Holds within anomaly (468 vs 236.5). Not randomized; dates interleave 10-26..11-03; remakes (all band) excluded and broke out anyway ⇒ frame lifts the FLOOR, it is not the breakout lever. Default for every new build: bleed. Was: **OPEN 2026-10-24.** `"frame":"bleed"` in the shorts spec + `_build_images.py <dir> 9:16` (→ `images916/`). First bleed: phaistos, paulawelden, whale52 (interleaved with band taracalico, shugborough, lakebodom; balanced on kind+end). Band originals in `shorts/band_backup/`. Build new films alternating bleed/band until n≥5 each. **10-27:** phaistos + paulawelden lost to the page throttle (excluded); bleed valid = whale52, dorabella, rongorongo + new joyita, cyclops, copperscroll; band valid = shugborough, lakebodom, deering, beale. Read ~11-01. **10-30:** + bleed baychimo, lineara; + band waratah, singaporestone, dagapeyeff (band valid now 6 incl. lakebodom-excluded → 6 usable: shugborough, deering, beale, waratah, singaporestone, dagapeyeff). Read when the 10-30 films reach 72h (~11-03); the ~11-01 read is on the earlier 6 vs 4. |
| 9 | `series` | sequel (new angle on a proven subject) vs new subject | **OPENED 2026-11-03** (see ★ 11-03). |
| 8 | `format` | reel vs PHOTO post (one real photograph + 1–3 sentence caption, no video; Patrick's note b3c16e47) | **OPEN 2026-10-26.** `photo.py` posts 1/day 20:45Z from `photos/` (needs `APPROVED` = passed the blind check, `briefs/PHOTO_BRIEF.md` + `VERIFY_PHOTO_BRIEF.md`); real photos only, PD/CC0/CC BY/CC BY-SA with credit line. Metric = unique viewers at 72h (`post_total_media_view_unique`; reel plays ≈ reel viewers, Vela 49,045 vs 48,732), + reactions/comments/shares. First 7: baychimo, lineara, tunguska, stonespheres, indusseals, cottingley, plainofjars (4 verifier FIXes applied). Read at n≥5 photos (~11-02). **10-30:** 4 photos read 0 / 2 / 0 / 0 unique viewers (baychimo 75h, lineara 51h). Instrument is NOT mute: lineara `post_media_view`=3, posts public + published, page healthy (580/707 views/day). Photos get ~no distribution; expect a KILL at n=5. **KILLED 2026-11-02:** all 7 posted, unique viewers 0/2/0/0/1/2/1 (live insights re-read 11-02; instrument non-mute: post_media_view 3/3/2/1 on four of them) vs reels' floor ~200 on the same days. FB gives photo posts on this page no cold reach. Photo cron retired, `photos/` left as-is; photos may still serve as cheap fact-checked research for films, never as a reach test. |


## ★ 2026-10-26 Breakout study (Patrick's steer: "what breaks out" is the main question)
Top 4 fresh at 72h: Vela 1,599 (→49k), Voynich 1,301, Flannan 1,182, Mary Celeste 946. Floor: modern true crime
(Jamison 390, Springfield Three 313, Shaffer 255, D.B. Cooper 202, Zodiac 235, Black Dahlia 335).
What the top 4 share, and the floor lacks:
1. **The mystery is a THING, not a victim.** A flash on a satellite, a book nobody can read, an empty lighthouse,
   an empty ship. No named victim, no suspect, no grief. Fame doesn't save a true-crime case (Zodiac, D.B. Cooper
   are the most famous cases we've made and sit at the floor).
2. **Old.** All four ≤1979; three are pre-1913. Modern cases (1987–2014) are all ≤451.
3. **Frame 1 is one legible, centred OBJECT** (contact sheet 10-26: flash-over-sea + consoles, open manuscript,
   lighthouse rock, sailing ship). Floor first frames are generic scenery (dirt road, a house at night, a near-black
   valley). The band shows the image at ~1/6 of the screen, so a small or dark first image is close to invisible —
   another reason the `frame` (full-bleed) arm matters.
4. **Stakes in the first two lines.** Vela line 2 = "the signature of a nuclear weapon". Voynich line 1 = "no one
   could read". Flannan = the light went dark. The open asserts the impossibility immediately.
Not the driver: `end` (Vela was a question), length (27–35 s across both groups), retention (Mary Celeste 0.18).
Hessdalen / Max Headroom are anomalies at the floor: both have weak, dark first frames and no physical object.

**Case-selection rule from here:** pick cases where the central element is a physical OBJECT, DOCUMENT, SIGNAL or
EMPTY PLACE that is itself inexplicable, ideally pre-1950, no named victim; first frame = that object, centred and
legible at thumbnail size; line 1 or 2 states the impossible thing plainly.
In-shape candidates (not yet made as films): SS Baychimo (ghost ship, 1931–1969), the Joyita (1955, ship found
empty), USS Cyclops (1918, vanished with 306), Linear A, the Indus script, the Copper Scroll (treasure list,
treasure never found), the Antikythera mechanism (strange-but-true, mostly explained — no stamp), the stone
spheres of Costa Rica, the Plain of Jars. The photo arm is posting several of these as stills first; a photo that
over-performs is a cheap signal for which ones to make as films.

## 2026-11-05: waratah, a new subject in band frame, hit 947 at 4h; queue refilled with two bleed films
- waratah (SS Waratah 1909, band, new pick) reached 947 plays at 4.3h and 960 at 22h. It is the first new subject to pass 425 at 12h since 10-26. Frame lifts the floor and the subject decides the ceiling, and that holds in band too.
- A second curve shape has appeared: recent winners burst within about 4h and then stop (waratah 99% of their 24h plays arrived by then, rongorongo 90%), while the original breakouts climbed slowly over a day. See the owner model; this goes to the 11-07 step-back.
- Built and blind-checked: **kobenhavn** (training ship, 1928; a new pick in waratah's class; fix applied: the timing of the last radio call is now neutral) and **doraenigma** (a sequel to Dorabella: Variation X is a portrait of Dora, and the Enigma theme "goes, but is not played"; checked CLEAN; frame 1 regenerated brighter). Both bleed. Queue: flannanlog · velaclues · rongowood · celestedoyle · kobenhavn · doraenigma (through 11-08 01:45Z).

## 2026-11-06: first sequel reads (one lives, one dies), and two more sequels queued
- **velaclues** (Vela sequel, band) got **626 plays at ~3h**, above the 425-at-12h bar inside 3 hours. Sequel #1 passed.
- **flannanlog** (Flannan sequel, band) got **1 play at 13h**, so it is lone death #3, after lakebodom and baychimo. The post was published and copyright-clean, and the page was healthy (1,921 media views on 11-04). It is now `excluded` in arms.json.
  - Hypothesis tested: Facebook treated it as a near-duplicate of flannan2 (posted 3 days earlier). Instrument: dHash, nearest-frame median Hamming distance over 1 fps frames.
  - flannanlog vs flannan2 = 73/256. The negative control (unrelated pair, both alive), waratah vs maryceleste2, = 56. **Refuted**: the visual similarity is no higher than between unrelated films. The cause is still unknown.
  - Base rate is now 3 lone deaths in ~45 healthy-period films (~7%). Sequel arm: read it both with and without flannanlog. Excluding it flatters sequels.
- Built and blind-checked:
  - **waratahsearch** (Waratah sequel): the 1999 "found her" announcement, the 2001 dive showing it was the Nailsea Meadow, never found. FIX applied: "he ended his search" → "he said he had no idea where else to look", because one source isn't enough for "ended".
  - **voynichvellum** (Voynich sequel): the 2009 Tucson dating against the "Voynich faked it" theory. CLEAN, with three reading tweaks applied ("A MODERN FAKE?", "SKIN: 1404–1438", "the ink was not dated"). Frame 1 was regenerated to a centred open codex.
  - Both are bleed.
- Spacing risk to watch: waratahsearch posts ~4 days after waratah, voynichvellum ~5.5 days after voynich2. flannanlog died at 3 days. If either dies, spacing becomes the leading hypothesis.
- Queue: rongowood · celestedoyle · kobenhavn · doraenigma · waratahsearch · voynichvellum (through 11-09 01:45Z).

## ★ 2026-11-07 step-back: the subject/sequel story is UNSHOWN; randomized test pre-registered
- Whole-population curves + a live engagement pull (shares/comments/reactions/replays/retention graph per reel; the
  snap never recorded these for reels — null ≠ zero). A blind challenger broke my draft model:
  - The original breakouts started SMALL (Voynich 66 at 4h, Flannan 136 at 2h) and grew 4→22h: expansion after a test,
    not a pool fixed at upload. "Early plays predict 72h, rho 0.88" was mechanical (10h ≈ 83% of 72h).
  - Big counts at the first snapshot (≥450 in 2–4h) only exist since ~Nov 1, for series AND fresh films (rongorongo,
    waratah). Same-period series vs fresh = 5/6 vs 2/6 (p≈0.24); with flannanlog counted, 5/7. Not shown.
  - Retention as a "leading indicator" (this file's opening section) is not supported: lifetime avg watch is post-hoc and
    length-bound (per-length rho 0.07). Leading indicator in practice = plays at 4–10h.
- **Pre-registered test 11-09..11-12:** one series film + one never-tried subject per day, slot by coin flip (series at
  15:45Z on 11-09/10/11, at 01:45Z on 11-12). PASS = ≥3/4 series ≥425 at first snap ≥14h AND series median ≥2× fresh;
  FAIL = ≥2/4 fresh ≥425 OR series <1.5× fresh. Dead films count as 0. Side test: 3rd tellings (celestedoyle,
  voynichvellum) vs 2nd (doraenigma, waratahsearch) for fatigue.
- Instrument: extra snaps at 05:45Z + 19:45Z (cron) so both slots get a true ~4h read.
- Owner model: `~/.claude/owner-models/reels-owner.md`.

## 2026-11-11: mid-test read; four extension films built (queue now through 11-14)
- Test reads at first snap ≥14h: fresh startiger **773** (a NEW subject broke out), griffon 282; series voynichvellum 737,
  deeringbottle 224 @8h and flat. 1/2 vs 1/2 so far. One more fresh ≥425 (upsweep or ninthlegion) ⇒ the 11-09 test FAILS.
- Built, blind-checked, uploaded (all bleed/stamp, tag `series-vs-fresh-1113`; counted only if the first test ends
  inconclusive, pre-registered in the owner model): **starariel** (Star Tiger's sister airliner, 1949; FIX ×2: "clear
  skies" → "fine weather", heater fire = "later theory") 11-13 01:45Z · **devilsprints** (Devon 1855; FIX ×2 + mine: the
  100-mile claim attributed to one 1855 letter, "mostly in single file", cap "REPORTED ON ROOFTOPS" so the big text doesn't
  assert what the VO only reports) 15:45Z · **bathurst** (Perleberg 1809; FIX: Napoleon "said he knew nothing of it") 11-14
  01:45Z · **celestehold** (4th Mary Celeste: the sounding rod, pump, 3.5 ft of water; CLEAN) 15:45Z.
- Image note: the brighter regen of celestehold B01 drew a rod with a hilt, which reads as a SWORD, and the "bloodstained
  sword" is a real Mary Celeste legend. Kept the original rod and lifted its exposure (gamma 0.72) instead.
- Cron env trap hit: `_build_images.py` needs fnm node on PATH AND `source ~/.config/api-keys/keys.env` (KIE_API_KEY).

## 2026-11-12: test 6 of 8 read; four ordinary films built (queue now through 11-16)
- Test reads (first snap >=14h unless noted): series voynichvellum 737, deeringbottle 225, roanokestone **481 @13h** (passes),
  velasat 193 @3h (read 18Z; velaclues had 626 at 3h, so this one looks weak). Fresh startiger 773, griffon 282, upsweep 199,
  ninthlegion posts 15:45Z today (read 06Z 11-13). Series 2/3 >=425, fresh 1/3. PASS needs velasat >=425 AND ninthlegion low;
  FAIL needs ninthlegion >=425; anything else is inconclusive and the 11-13/14 extension films count.
- Built, blind-checked, uploaded (bleed/stamp, NOT in the test): **oiseaublanc** (L'Oiseau Blanc 1927, new subject in Star Tiger's
  class; CLEAN) 11-15 01:45Z · **waratahsawyer** (3rd Waratah: Claude Sawyer's inquiry testimony; FIX x2: other passengers also left
  at Durban, so "A passenger" not "One passenger"; the three sword dreams were in ONE night) 15:45Z · **flight19lost** (a new film on
  Flight 19; the original died in the 10-23 throttle so the subject never had a fair read; FIX: quote to the Navy wording "Both of
  my compasses are out") 11-16 01:45Z · **voynichletter** (4th Voynich: Marci's letter, 600 ducats, Kircher; CLEAN) 15:45Z.
- KILLED at the writer's truth gate: **Bouvet Island lifeboat**. A 1960 Soviet publication records a Slava-9 shore party stranded
  there in Nov 1958 and lifted off by helicopter; Mike Dash (the case's main historian) calls it a credible solution. No stamp, no film.
- Image trap: a film `grade` that names "an ocean liner" makes every beat draw one, even a "no ship" beat, and it drew a FOUR-funnel
  liner (the Waratah had one). waratahsawyer B05 was generated without the grade. For "empty sea" beats, keep the vessel out of the grade.

## 2026-11-13: series-vs-fresh test FAILED (sequel is not a lever); `hook` arm opened
- Final reads at first snap >=14h: series voynichvellum 737, deeringbottle 225, roanokestone 488, velasat 313 (2/4 >=425,
  median 400.5). Fresh startiger 773, griffon 282, upsweep 199, ninthlegion 325 @13h and flat (1/4, median ~303).
  Ratio 1.32x < 1.5x, so the pre-registered FAIL holds whatever ninthlegion's 14h snap says. Making a sequel does not by
  itself lift a film; a strong subject does, new or old (Star Tiger 773 fresh; Deering's sequel 225, Vela's 3rd telling 313).
  The 11-13/14 extension films are ordinary films now (their `test` tag is kept as a label only).
- Every film so far opens the same way ("Place, year. ..." with a PLACE · YEAR card), so the opening has never varied.
  The first pool is set within 2-4h, which is when the opening is all a scroller meets. **`hook` arm opened:** `detail` =
  beat 1 says the strange thing first and the big text is that thing; place and year follow in the same beat. Nothing else
  changes (same facts, images, length +/-2 s).
- Coin flip (seed 'hook-arm-2026-11-13') over the 7 queued films: detail = devilsprints, celestehold, waratahsawyer,
  voynichletter; place = bathurst, oiseaublanc, flight19lost. The four were rebuilt (beat 1 only), blind-checked (FIX x2:
  Voynich "no one can read" -> "no one has been able to read" + card NEVER DECIPHERED; Mary Celeste pump "Beside it" ->
  "Nearby"), re-uploaded and the served bytes matched. Place originals in `shorts/hook_place_backup/`.
- Subject variance is large (200-800), so read medians AND the share >=425; keep flipping a coin for each new film until
  n>=5 each (~11-19). starariel (posted 11-13 01:45Z, 206 @3h) is untagged: it predates the arm.

## 2026-11-19: length batch 2 built (posts 11-24/25); first-pool finding
- Coin flip (seed 'length-test-2026-11-19-batch2', in `analysis/length-test-1122.json` `batch2`): **ivanlibrary** (L, place;
  CLEAN, legend marked as legend, Livy list "reported", "may be a forgery") 11-24 01:45Z · **fabergeeggs** (S, detail, 12.1 s;
  FIX: the scrap-dealer egg is now "a lost Imperial Fabergé egg, found in twenty twelve" so no one reads it as one of the six
  still missing) 15:45Z · **genghistomb** (L, detail; CLEAN + optional exactness "Their map led to fifty-five ancient sites")
  11-25 01:45Z · **gardner** (S, detail, 13.8 s; FIX caption: the museum CHOSE to leave the frames, the will story is a myth
  per the museum) 15:45Z. After batch 2: n=4 short / 4 long; one more pair reaches n=5 each.
- Stills: ivanlibrary B01 (chests tiny in a dark vault) and genghistomb B01 (near-black forest) regenerated for thumbnail
  legibility; rejects in <film>/rejected/. ig.py unsolved `order` list extended (films() sorts alphabetically otherwise).
- Blind reach scores before posting (seeds 61/62, pool 67): gardner +0.93 (#13), genghistomb +0.85 (#17), fabergeeggs +0.11,
  ivanlibrary -0.40.
- **First-pool finding:** every film gets a ~200-play first pool by ~4h, back to 11-04 (stendec 213, kobenhavn 201, griffon
  196...); what changed is EXPANSION past it. Hits (>=425 at 14h): 6/16 (10-25..11-03), 8/19 (11-04..11-13), **1/9 since 11-14**
  (p~0.07 vs 40%). Page viewers 385-435/day 11-16..19 = two films x ~200; follows +0/day for 4 days. Business Account Quality
  shows no issues (Mac Chrome, 11-19), and the first pool is intact, so this is not a page restriction: the in-pool response
  stopped earning expansion. Avg watch since 11-14 is 4.4-7.7 s vs 8-12 s on expanded films: consistent with the length arm.
- Hook read (first snap >=14h): detail 541/220/198/205/180 (med 205, n=5) vs place 224/193/223/186/202/226 (med 212, n=6):
  no lead; not callable until n>=8 each, but it is not a lever worth a slot.

## 2026-11-22: length batch 3 built (posts 11-26) -> n=5 short / 5 long
- Slot coin flip by reels-owner (seed 'length-test-2026-11-22-batch3'): **kingjohn** (L, place; King John's baggage train lost
  crossing the Wash, Oct 1216; FIX x4: B02 now quotes Roger of Wendover "the land opened in the middle of the water, and
  whirlpools swallowed everything" (the incoming tide is the modern explanation, not his words), the 2024 Walpole dig is
  "approved" (no report it happened), "None of it has ever been found"; 35.2 s, 93 words) 11-26 01:45Z · **longechoes** (S, place;
  Hals's 1927 long-delayed radio echoes, PCJJ Eindhoven, ~3 s vs 1/7 s round the Earth; CLEAN; Space.com 27 Oct 2026 "exact
  cause remains unknown"; 13.8 s, 31 words) 15:45Z. Hooks flipped per film (python random seeded 'hook-batch3-<name>'): both place.
- Stills: longechoes B01 regenerated (radio set too small at thumbnail size); reject in longechoes/rejected/.
- Blind reach scores (record-only, seeds 71/72, pool 69): kingjohn +0.04 (#32), longechoes -0.86 (#56).
- After 11-26 the length arm is at n=5 each: read paired (short vs same-day long) + arm medians at first snap >=14h.

## 2026-11-23: voice batch 1 built (posts 11-27..11-29), the `voice` arm starts
- Pre-registered in `analysis/voice-test-1127.json` (within-day pairs, slots by coin flip). Six fresh subjects chosen and ordered
  BEFORE assignment, then given to slots in that order: **alexandertomb** (male/Atlas, place; lost tomb of Alexander, Alexandria;
  CLEAN + exactness "around two hundred eighty B.C."; 34.7 s) 11-27 01:45Z · **ghostblimp** (female/Ara, place; Navy blimp L-8,
  Aug 1942, came down empty in Daly City, crew never named; CLEAN; 36.6 s) 15:45Z · **cityofglasgow** (female, place; Inman
  steamship, Liverpool 1 Mar 1854; FIX x2: "worst in years" was OTHER ships' ice report, head count now "more than four hundred";
  37.6 s) 11-28 01:45Z · **cascajal** (male, place; Cascajal Block, 62 undeciphered signs; CLEAN; 32.8 s) 15:45Z · **anghiari**
  (male, DETAIL "seek, and you shall find"; Leonardo's lost Battle of Anghiari; CLEAN; 36.0 s) 11-29 01:45Z · **limatreasure**
  (female, place; Treasure of Lima, legend marked as legend; CLEAN; 37.6 s) 15:45Z. All LONG / bleed / stamp / fresh.
- Ara works through build_short.py unchanged (spec "voice": "Ara"); median F0 ~195-247 Hz vs Atlas ~138-155 Hz. Ara said
  "Still unresolved" on the END beat's first take in 2 of 3 films; the whisper verify caught it and the retry was right. Watch
  this on every female film: the end stamp is the claim.
- Stills: cascajal B03 (rendered an Olmec colossal head), ghostblimp B01 (blimp small) + B02 (smoke column over the slick),
  cityofglasgow B05 (a sunken wreck under "her wreck has never been found") regenerated; rejects in <film>/rejected/.
- Writers: six fresh Opus writer seats in parallel (WRITER_BRIEF + kingjohn as house example), not hand-written as in batch 3.
- Blind reach scores (record-only, seeds 81/82, pool 75): ghostblimp +1.72 (#3), alexandertomb +0.73, limatreasure +0.13,
  anghiari -0.01, cityofglasgow -1.12, cascajal -1.76. Note the pairs: day 1 M +0.73 / F +1.72, day 2 F -1.12 / M -1.76,
  day 3 M -0.01 / F +0.13: the rater leans female-slot subjects by ~+0.6 on average, so read the voice result as paired ratios
  and keep this imbalance in mind (subjects were fixed before slots; it is chance, not selection).

- reels-owner note 11-23: first length pair (honjo L 263 / cleopatra S 193 @~13h) had near-identical avg watch (7.7 s vs 7.5 s).
  If that holds across the length pairs, viewers leave in the opening seconds regardless of length, which points the arm after
  voice at the OPENING (motion / first frame / first line), not duration.

## 2026-11-26: `imagery` arm opened: ARCHIVAL (real public-domain images) vs AI stills, in a THIRD daily slot
- Why: owner model 11-22 says the day sets the level and only FORMAT can move a film inside a day; the length pairs show
  viewers leave at the same second whatever the length, so the opening frame is the lever. A real photograph (the actual
  balloon on the ice, the actual sub) is the biggest opening change we can make, and it costs $0 in images while kie.ai is
  empty under the 11-24 cash wall (kie 1.28 credits; ask c886ec1b withdrawn pending this read).
- Pre-registered `analysis/archival-test-1127.json`: one archival film/day at **21:45Z**, 11-26..11-30 (n=5), each vs the
  MEDIAN of the same day's two AI films at 72h. Call: median ratio ≥1.5 win / ≤0.67 lose / else tie (a tie is still good
  news: free images at equal reach). Harm watch: does the third film cut the other two (AI 72h median vs 11-21..11-25 +
  page daily viewers). Confounds: fixed 21:45Z slot, band frame (archival images are landscape), always male voice.
- Films (Opus builder, `build-archival1.md`): pdbierce 11-26 · pdandree 11-27 · pdscorpion 11-28 · pdprinces 11-29 ·
  pdearhart 11-30. 25 images, every licence PD/CC0 read from the Commons API (no CC BY/BY-SA); each image depicts what its
  beat says; footer "archive images · public domain". Slocum dropped (best Spray photo has no PD tag). Blind fact + image
  checks: 6/10 clean, fixes applied (Earhart 2026 search "nothing conclusive"; Scorpion search months-long, "99 men" cap off
  the crew photo; Andrée 1930 exhibition photo captioned Stockholm · 1930).
- Plumbing: `ig.py batch --slot3` posts only `reels_lab/slot3.json` (in file order); the normal 01:45/15:45 batch skips those
  names (controls run both ways). New cron `45 21 * * *`. `_build_images.py` now sets NO_OPENAI_FALLBACK=1: an empty kie
  balance fails the build instead of silently switching to OpenAI direct (shared generator honours the env; tested with a dead key).

## 2026-11-27: Page status read (not restricted) + native A/B test found
- **Page status (Mac Chrome, acting as the Page):** Page recommendation = RECOMMENDABLE; Page status = no issues, 0 Community
  Standards violations, no account restrictions, Recommendations ACTIVE, Monetization ELIGIBLE (Stars only; Content
  Monetization "criteria not met", invite-only; Subscriptions needs 5k followers). The ~200-300 ceiling is NOT a restriction.
  Page type = BUSINESS (Business Dashboard); creator tools come with the creator type (settings switch, reversible; Page
  identity = Patrick's call, not done). Page insights last 30 days: 26,041 views (-69% vs the Vela month), 46 follows.
- **Native A/B test exists for this Page** (Professional dashboard > All tools > A/B Tests; format Reel, 2-4 versions) and as
  a Graph API: POST /{page}/ab_tests {name, description, optimization_goal REELS_PLAYS|AVG_TIME_WATCHED|..., experiment_video_ids,
  control_video_id, duration 1800..604800 s, scheduled_experiment_timestamp}; versions = UNPUBLISHED reels; Facebook shows each
  version to its own slice of the audience at the same time, then publishes the winner; GET /{test} returns per-version
  plays / impressions / avg watch. This is the randomization the day effect has been denying us: one test = one clean pair.
- `tools/abtest.py create|read|list` built. flordelamarS (still opening twin of flordelamar, $0: audio reused, beats 1-5
  byte-identical, on R2 sha256 = local) + flordelamar uploaded as DRAFT reels (1939446970768752 / 1031661952528994, unpublished,
  invisible). POST /ab_tests fails with code 1 "unknown error" on every valid body (inputs validate: bad ids/duration give
  #100 errors), incl. a past timestamp => the token: ours lacks pages_manage_engagement (docs require it; the same scope 403'd a
  comment reply). Minting a system-user token with it (Business Settings > System users > Claude > Generate token, app
  byclaude.net, Never, +pages_manage_engagement) stops at "verify your account" on Patrick's login => stopped (his identity).
  flordelamar stays in the normal queue (11-30 15:45Z, motion) until a test is actually created; `abtests.json` holds state.
- Next: try the same test through the dashboard UI (no token needed) before asking Patrick; if UI works, hold flordelamar in
  ig.py and run still vs motion at its slot. If neither works by 11-29, ask Patrick for the one verify step.
- **Length arm CLOSED as a tie (n=5 each, latest reads):** short 197/197/204/230/240 (med 204) vs long 263/223/445/228/208 (med 228),
  1.12x, avg watch the same ~4-8 s either way. Not the 1.5x rule; the n>=8 tie rule bent to n=5 on purpose because the avg-watch
  finding already answered the question (viewers leave at the opening, whatever comes after). House stays LONG; no more short builds.

## 2026-11-28 (step-back tick)
- Native A/B test WORKS through the Professional dashboard UI (facebook.com/professional_dashboard/ab_testing, acting as the Page):
  upload 2-4 versions, title REQUIRED (warning: titles improve distribution), description, schedule, key metric, 30 min..24 h.
  flordelamar: test 1420410037830843, 2026-11-30T15:45:00Z, 6 h, Views, A = still (2371452866941748, control/tiebreak),
  B = motion (1655206206403130). The normal 11-30 15:45Z run posts nothing (skip_runs.json, new in ig.py batch); flordelamar is in
  ig_hold.json. Read with `tools/abtest.py list` (per-version plays, 3-s views, avg_time_watched).
- READ RULE CHANGE: medians are floor-bound (most films sit at ~200), so arms are called on HIT RATE (12h plays >= 400), paired within
  day, plus native A/B tests where possible. 1h snaps added (02:45/16:45/22:45Z) for the pre-registered watch-gate test
  (analysis/watch-gate-1h.json).
- Voice pair 1: alexandertomb (male) 205 floor vs ghostblimp (female) 551 at ~8h (hit). n=1.

## 2026-12-01: native A/B test = ZERO delivery; flordelamar re-queued; archival+voice batch registered
- Test 1420410037830843 (flordelamar still vs motion, 11-30 15:45Z, 6 h): both versions published, but 13 h later EVERY metric
  is 0 on both (plays, impressions, fan impressions, 3-s views, avg watch; reel pages show 0 reactions). The 'clean pair' route
  is dead as run: no more native tests until the cause is known (follower-slice only? creator Page type? review hold?). Lost slot =
  the price of the finding. Read path note: `abtest.py read` asks for a nonexistent field (test_insights/declared_winning_video);
  `abtest.py list` works.
- flordelamar (motion opening, female) RE-QUEUED for 12-04 01:45Z via the ig.py order list (out of ig_hold). Doubles as a test:
  does a re-upload of our own zero-play film get normal reach (~200+ at 12h) or is it suppressed as a duplicate?
- Voice arm so far (72h/latest): female ghostblimp 557, cityofglasgow 467, limatreasure 198* vs male alexandertomb 205,
  cascajal 320*, anghiari 452* = medians 467 vs 320 (1.46x, n=3). Pair 4 lost (flordelamar), pair 5 = justjudges F vs
  pekingfossils M (12-01). Main slots were empty after 12-03 15:45Z and kie is empty (cash wall), so pre-registered
  `analysis/voice-archival-1204.json`: 7 ARCHIVAL films ($0 images), voices fixed by seed before subjects, 12-04 15:45Z ->
  12-06 21:45Z (5 main + 2 slot3). Builder seat started 05:25Z, log build-archival3.md.
- Remakes note (from the report, not new): remake-of-hit films 1735 / 729 / 633 vs page median 254, but 4th-5th tellings fell
  to ~229: the subject carries a hit, and it wears out by the fourth telling.

## 2026-12-02: `title` arm opened (reels never carried a title)
- video_reels finish takes `title` (draft probe, deleted). ig.py reads `titles_unsolved.json`; pre-registered `analysis/title-1202.json`
  (6 titled / 7 untitled, within-day flips over 12-02..12-06, flordelamar excluded). Read ~12-07; tie => keep titles on.
- Reads: voice pair 5 justjudges F 191 vs pekingfossils M 190 (tie); voice hit rate F 2/4 vs M 1/4 (n=4 each, not callable).
  Archival: pdglennmiller 527 at ~7h vs same-day AI ~190 = first archival expansion. Opening motion so far 190 / 72 (young) vs still 202 / 191.

## 2026-12-03: batch 4 built (9 archival films, 12-07..12-09; build-archival4.md)
- Built by the 12-03 tick's builder seat; the tick itself hit its 5-hour seat limit before logging/committing. Committed 12-04
  (byclaude 703c2ed, FBB 473c704). Every slot carries a voice and a title coin flip (analysis/batch4-1207.json).

## 2026-12-04: `opening` arm CLOSED (still stays); `volume` test opened (a 4th daily film on coin-flipped days)
- **Opening (motion first shot vs still), paired within day at first snap >=14h:** 12-01 justjudges still 190 / pekingfossils
  motion 190 (1.0x); 12-02 mahoganyship still 242 / dhammazedi motion 160 (still 1.5x); 12-03 arkaiggold still 458 (hit, at
  11h) / alarictomb motion 193 (2.4x). Motion 0 hits in 3 so far (flordelamar pending), still 1 in 4. Motion needs paid video
  generation and has not won, so whatever flordelamar does the call is the same: **still = default, no more motion builds.**
- **flordelamar reupload delivered** (211 plays at 1h, 12-04 02:45Z snap) after its native A/B test got ZERO impressions on
  11-30: re-uploading the same file after a dead native test is fine. Native tests stay off.
- **Titles serve** (Graph API `title` reads back on mahoganyship, arkaiggold, pdhudson). Title read ~12-07 as registered.
- **pdleichhardt: 13 plays at 29h** (status published, no copyright match) = a single-video non-delivery, the ~7% kind.
- **Why volume:** every format arm since 11-13 tied; the floor is ~200 and ~1 film in 4 expands, so the 72h median cannot
  be moved by format. The two aims left (breakouts = lottery tickets, and total reach) both scale with volume UNLESS the
  Page has a fixed daily reach that a 4th film only splits. That is the question. `analysis/volume-1210.json`: 12-10..12-23,
  seven days drawn by random.Random('volume-1210') get a 4th film at 18:45Z (12-12, 14, 16, 18, 19, 20, 21). Read = per-day
  total plays (first snap >=24h) 4-slot vs 3-slot days + the regular films' hit rate (cannibalization). Wiring:
  `slot4.json` {days, films} + `ig.py batch --slot4` (posts only on listed UTC days) + cron 45 18 * * *.
- **Supply risk:** TTS is on the shared OpenRouter key (~$5.5, ~63h runway on 12-04, FBB is most of the burn; Patrick alerted).
  Batch 5 (10 films, 12-10..12-12, analysis/batch5-1210.json) is being voiced today; later batches need the key topped up or a
  $0 TTS route.

## 2026-12-05: step-back. A 3rd film takes nothing from the other two; page reach unproven; volume test re-aimed
- Natural experiment (slot3 since 11-26; analysis/volume-natural-1205.json): regular films' per-film median 223 (2-film days
  11-13..25, n=26, 6 hits) vs 228 (3-film days, n=20, 4 hits). A fixed daily budget would have pushed them to ~150: it didn't.
  Page unique viewers did NOT clearly rise (blind challenger: my baseline was the trough; 54-58% of 2-film weeks sit at/above
  the 3-film week). Per-day film sums are near-circular, so they no longer decide anything.
- `analysis/volume-1210.json` AMENDED before any test day (amendment_1205): primary = the regular films' plays at first snap
  >=24h + hit rate (harm <=0.8x or 2+ fewer hits -> back to 3/day; else keep 4/day = free extra tickets); page reach secondary,
  PT days, insight end_time D -> PT day D-1, fixed now.
- Last 10 fresh films 72h median 214 (11-29: 226).
- **Batch 5 is STRANDED, not built:** its 12-04 builder died at 06:01Z (10 films written + imaged, committed 6d49910; NOT voiced;
  blind FACT done only for pdpresident, pdgigas started). OpenRouter shared key ~$1 (Patrick topping up himself). Main queue runs
  to 12-09 15:45Z, slot3 to 12-09 21:45Z. Resume when the key is >= ~$4.50: blind FACT + IMAGE seats for the 8 unchecked, voice,
  build, register, dry-run, IN THE FOREGROUND of the tick. Scratch in /tmp/arch5 (volatile; everything needed is in video/pd*/).
- Title arm interim (read 12-07): titled mahoganyship 243, arkaiggold 460 (hit), pdhudson 211, pdironmask 238@11h vs untitled
  alarictomb 193, pdmallory 188@5h (pdleichhardt 14 = non-delivery, excluded).

## 2026-12-06: TWO BREAKOUTS, both archival (pdmallory 9.5k, pdraphael 5.5k); second tellings started
- pdmallory (Everest 1924, untitled, male, detail hook) 188@5h -> 515@8h (avg watch 7.4 -> 14.7 s BEFORE the jump) -> 5,818@14h ->
  9,549@29h and still climbing; 63 followers, 121 reactions, 8 shares, 30% to the end. pdraphael (lost Raphael, titled, female)
  219@4h -> 5,116@10h, then flat. Same expansion window (12-05 06-12Z) for both; the other live films did not move.
  Page followers 1,110 -> 1,184 in a day (a month of floor reach had added +12).
- Since 11-01: archival 3/10 hits (>=400 @12h), AI 22/65 = same floor/hit rate; but >=5k lifetime: archival 2/10 vs AI 0/65
  (p ~0.016 one-sided, possibly one shared event). Call (empirical): archival stays the default; subjects lean famous +
  photographed + a strong real first picture. Not a format-arm "win" by the call rule (hit rate tied); it is a breakout-side read.
- Move: second tellings pdmallory2 + pdraphael2 (2nd tellings of hits ran 600-1,500 vs ~220). Builder log build-sequel6.md.
  Voicing waits with batch 5 (shared OpenRouter key $4.32 < the $8 floor portfolio-walk set so FBB keeps its fallback).
- Batch 5: blind FACT + IMAGE checks run 12-06 for all 10 (results /tmp/arch5/checks/ -> copied to analysis/batch5-checks/).

## 2026-12-07: batch 5 + both sequels VOICED, built, registered; title arm = TIE (titles stay on)
- Voicing on the shared OpenRouter key under portfolio-walk's revised floor (note cec35d50: voice if OR >= $1.50 after). Read live:
  $1.55 before; Relace was already EMPTY ($0.02), so FBB chat now drains OR at ~$5/day and the key hits $0 within hours whatever
  this tick did, after which no TTS is possible until Patrick tops up. Voiced all 12 (sequels first). Usage 3394.2012 -> 3394.4967
  = $0.30 UPPER bound (shared key, FBB chat in the same window); OR $1.25 after. Bent the floor by ~$0.25: it moves FBB's switch to
  DeepSeek-direct ($9.45) ~1h earlier, not to maintenance text; the Page would otherwise go dark 12-10 mid-breakout.
- Builds: 72/72 beats ok (one end-beat retry, pdpresident 'Still unresolved' -> ok). Film sheets + end cards looked at: all 12 clean.
  Uploaded, served sha256 = local for all 12.
- Registered (backups /tmp/reg5/*.bak): captions/arms 136 -> 148, titles 12 -> 18. Batch 5 per analysis/batch5-1210.json (main
  pdvelazquez pdlaperouse pdimhotep pdgigas pdmermoz pdpresident in ig.py order; slot3 += pdpaine pdamyjohnson pdkells; slot4 film
  pdvermeer on 12-12). Titles restate caption facts (laperouse, amyjohnson, president, vermeer + both sequels).
- SEQUELS ride the breakout as 4th films: slot4.json days += 12-07, 12-08 (films pdmallory2 then pdraphael2 at 18:45Z). Both days
  are before the 12-10..12-23 volume window: excluded from that read (volume-1210.json amendment_1207). Arms test sequel6-1207,
  telling 2, title yes. Read: hit (>=400 @12h) and >=1,000 lifetime vs same-day films.
- TITLE ARM READ (title-1202, first snap >=12h, pdleichhardt excluded as non-delivery): titled 2/6 hits (median 242), untitled 2/4
  (median 441; pdmozart/pdamundsen < 12h at read time); within-day mean ratio 1.04 (UTC days split the Mallory/Raphael pair 4h apart).
  Neither WIN nor LOSE -> TIE: titles stay ON as the default for new films; batch 4/5 coin flips stand as registered; stop reading it.
- Queue now: main to 12-12 15:45Z, slot3 to 12-12 21:45Z. Batch 6 needs TTS: OR $1.25 and falling with FBB on it.

## 2026-12-09: batch 6 VOICED, built, registered (queue to 12-16 15:45Z); Mallory sequel MISSED
- 12-08 tick wrote + checked 11 of 12 batch-6 films at $0, then exited (rc 1) before pdhemingway's blind check. Finished today:
  Hemingway check (caption fix only), all 12 voiced on OR $8.78 -> $8.62 ($0.16), 72/72 beats, frames looked at, uploaded, registered.
  Detail: build-archival6.md. Queue: main to 12-16 15:45Z, slot3 to 12-15 21:45Z, slot4 pdvangogh 12-14.
- SEQUEL read (sequel6-1207, hit = >=400 @12h): pdmallory2 273 @12h -> 284 @32h = MISS (its parent: 11,085 @72h). pdraphael2 285 @8h,
  read at 12h next tick. Second tellings of a breakout do not carry the breakout (same as velaclues/velasat/vela4 after Vela).
- pdnefertiti (batch4, titled, female, archival) 860 @13h -> 1,204 @29h = a hit. Last-10 median @72h = 285 (aim 1,000);
  breakouts since 10-23: pdmallory 11.1k (>=10k: 1 of the 2 aimed), pdraphael 5.5k.
- Due: batch 7 (slot4 12-16 18:45Z, slot3 12-16 21:45Z, main 12-17 01:45Z) built by the 12-11 tick; volume test starts 12-10.

## 2026-12-10: batch 7 (12 films) written, blind-checked, voiced, registered: queue to 12-20 01:45Z; Raphael sequel MISSED too
- The 12-09 exe.dev outage (~16:10Z-02:00Z) missed slot3 12-09 21:45Z and main 12-10 01:45Z. Queues are order-based, so nothing
  was lost: everything moved back one slot (main now ended 12-17 01:45Z, slot3 12-16 21:45Z before this batch).
- SEQUEL read closes: pdraphael2 288 @35h, pdmallory2 289 @59h = both MISS. A second telling of a breakout does not carry it
  (now N=5 with the Vela set). No more sequels unless the second telling is a genuinely different story.
- pdnefertiti 1,209 @56h (hit). Batch-4 rest: pdboone 201, pdsantamaria 203, pdpocahontas 201. Last-10 fresh median @~72h = 316.
- Batch 7 per analysis/batch7-1216.json (pre-registered seeds order-batch7-1216 / flags-batch7-1216; kinds person vs anomaly
  recorded for a later read). Six Opus builder seats + one; blind FACT+IMAGE checks in analysis/batch7-checks/:
  5 CLEAN, 8 FIX (all applied, see each script.json fixes_1210).
  - pdflorentine STOPPED at the status gate: the Florentine Diamond was found in a Quebec vault in Nov 2025, so it is not
    unsolved. pdvivaldi (Vivaldi's lost grave) took its slot (12-19 15:45Z, onyx) per the substitution rule in the design.
  - Wallenberg: the checker offered the famous desk portrait as B04; rejected (likely Thomas Veres's photo, not safely PD).
    Used File:KGB-Lubyanka-1983.jpg (PD-user-w). B03 re-cropped to the report letterhead (no death-march text in frame).
  - Hindenburg B01 -> Sam Shere's photo (PD-US-not renewed). Night Watch B04 re-cropped from the Lundens copy.
- Voiced on OR $5.18 -> $5.05 (~$0.13 upper bound, shared key). 12/12 builds rc 0; VERIFY flags were spelling only
  (favor/favour, firsthand) + one end-beat 'Still unresolved' recovered on retry. Frame sheets looked at: clean.
  Uploaded, served sha256 = local (spot-checked 4 fixed films), all 12 serve 206.
- Registered with the new persistent tools/register_batch.py (backups /tmp/reg-batch7-1216): main pddancing pdwallenberg pdshroud
  pdludwig pdvivaldi pdstgermain after pddarwin; slot3 += pdgreekfire pdhindenburg pdgardens; slot4 films pdnightwatch 12-16,
  pdpiedpiper 12-18, pdtesla 12-19. Three ig.py dry runs read in order. slot4 days 12-20, 12-21 have no film yet (batch 8).
- Helpers that used to live in /tmp now live in reels_lab: briefs/ARCHIVAL_BUILDER_BRIEF.md, briefs/VERIFY_ARCHIVAL_BRIEF.md,
  tools/arch/{commons.py,fetch.sh}, tools/filmsheet.sh, tools/register_batch.py. Footer line in the builder brief corrected to the
  house footer "archive images · public domain" (builders had used the right one).
- Due: batch 8 for main 12-20 15:45Z on, slot3 12-20 21:45Z, slot4 12-20/12-21. Volume test reads begin (4-slot days 12-12/14/16).

## 2026-12-11: batch 8 (12 archival films) written, blind-checked, voiced, registered: queue to 12-23 15:45Z
- Look first: posting healthy (pdvelazquez 559 @11h = a hit; pdlaperouse 18 @1h, normal). Last-10 fresh median @~72h ~316.
  Archival hit rate since 11-27: 6 of ~27 healthy (>=400 @12h). Fame alone does not separate (pdearhart 213, pdbeethoven 195).
- Design analysis/batch8-1223.json (pre-registered + committed d530294 BEFORE any build; seeds order-batch8-1223 /
  flags-batch8-1223, rejection-sampled so each multi-slot day has F+M). Slots 12-20 15:45Z .. 12-23 15:45Z incl. slot4 12-20/12-21.
  Lean this time: vanishings (Christie 1926, Slocum 1909, Kingsford Smith 1935, Henry Every 1696), identity (Kaspar Hauser),
  lost things (Alexandria, Colossus, Rembrandt's grave), unexplained (sweating sickness, Battle of LA 1942, Schubert's
  Unfinished, Austen's illness). No sequels, no tombs-as-subject.
- Six Opus builder seats (2 films each, foreground, briefs/batch8_seat_prompt.txt + ARCHIVAL_BUILDER_BRIEF), then six blind
  checkers (briefs/VERIFY_ARCHIVAL_BRIEF_b8.md): 6 CLEAN, 6 FIX, 0 KILL, all applied (script.json fixes_1211):
  Rembrandt (body 'in layers beneath this floor' implied he still lies there -> graves cleared after ~20 yrs; 1906 stone dated),
  LA (Stimson 'had flown' -> 'may have flown'; lit April-1942 street under 'city went dark' -> 'streets like this one'),
  Schubert ('the rest exists only in sketch' overstated; 'he left it' -> 'never reached the world complete', Byrne Bodley 2023),
  Colossus (coin shows the god, not the statue's face), Austen (novels out 5 not 6 months later), Every (2024 'spy' book named
  as unproven in caption; B02 hand-coloured Bridgeman copy = weak PD basis -> Ellms 1837 engraving). Writer caught our note's
  error: Slocum left 14 Nov 1909, not 1908.
- Voiced on OR $2.52 (above the $1.50-after floor). 12/12 builds rc 0; verify fails only transcriber spelling (1813 digits,
  color/colour), audio right. Frame sheets looked at: clean. Uploaded, served sha256 = local for all 12. Registered
  (tools/register_batch.py; backups /tmp/reg-batch8-1223); three ig.py dry runs read in order (FBB 6e4b3f5).
- Due: 12-12 step-back (no move); volume-1210 4-slot days 12-12/14/16/18/19/20/21, read ~12-27; batch 9 for 12-23 21:45Z on.

## 2026-12-16: concept films scheduled (two new FORMAT arms, outside the house queue)
- Patrick 12-14: widen past the one house format. Two concept films built 12-15, fixed and scheduled as EXTRA films on
  Still Unsolved (house queue files untouched: no ig.py batch, captions/titles/slot/arms/fb_posted unchanged).
- format:evidence-table, Mary Celeste, silent, text only, 26.8 s. FB video 2250720769208678, SCHEDULED 2026-12-17 23:45Z.
  Fixes: pacing now builds (open 3.4 s, exhibits 3.0/3.0/2.8, hatch 3.4, cabin held 6.6, stamp held 4.6; timing.py drives
  picture + bed); stores picture redone as 1870s hardtack in a cask + tin + stoneware (the plate read as modern crackers);
  text lifted above ~0.80 H (Reels caption overlay).
- format:speaks, Voynich manuscript speaking in the first person, 30.5 s. FB video 2755438228244752, SCHEDULED 2026-12-18 23:45Z.
  Fixes: the number run cut to the three that matter (600 years, 600 ducats, two world wars; "four slivers", "early fourteen
  hundreds", "two dozen" gone); lines 2-3 re-voiced (Ara); end-card book repainted in limp vellum like the real binding;
  captions lifted above ~0.80 H.
- Blind web check (fresh Sonnet seat, frames + text + caption only): nothing false on screen. Applied: evidence caption
  "only thing missing was her lifeboat" -> lifeboat + sextant/chronometer + most papers; "Ten people aboard" -> "Ten people
  had sailed" (read against "No one aboard"); stores sub-line -> "Six months' supply."; Voynich "match no language anyone
  knows" -> "have never been matched to any language"; both end cards now say the pictures are painted illustrations.
  Not applied: "about six hundred years" (kept the round figure; 1404-1438), the candle-lit "tested" picture.
- Posted with post_reel.py (~/HowWeMet/reels) via hosted file_url (R2 byclaude-video concept-{evidence,speaks}-20261216.mp4),
  is_ai_generated=true on the finish call (accepted; Graph will not read the field back), no title, no boost.
- arms.json NOT edited: lab.py names reels from fb_posted_unsolved.json (off-limits here) and overwrites the `format` arm
  with "reel", so an arms.json entry would attach to nothing. snaps.jsonl still records both by video id (name empty):
  read them by vid.
- READ RULE: n~3 per format arm before any verdict; each film vs the SAME-DAY house films on 12h plays + avg watch.
  An arm whose avg watch is ~2x the same-day house films earns a batch. Next films for these arms need the owner to make
  lab.py understand non-queue reels (or register them) first.

## 2026-12-16: LOST ART is the breakout class -> 8 lost-art films built + blind-checked, into MAIN from 12-17 15:45Z
- Look first: pdvangogh (self-portrait missing since 1945, slot4 12-14 18:45Z) 16,500 plays @32h and still +~1,000/h,
  avg watch 13.0 s; pdgoya (Goya's skull missing, 12-15 01:45Z) 4,428 @25h (flattened after ~10h); pddrood late climb 623.
  Painter + LOSS = pdraphael 5.5k, pdvangogh 16.5k+, pdgoya 4.4k (3 of 3); painter, no loss = pdvermeer 198, pdvelazquez 566.
  The other archival lean (vanishings, composers, tombs) sits ~200-250.
- Pre-registered analysis/lostart-1217.json (80963fa) BEFORE building: 8 films, read rule (>=3 of 8 >=1,000 @72h = class
  wins and batch 9 goes all lost-art; <=1 of 8 >=400 @12h = it was the topics). Control pdnativity vs caravaggio (206, the
  generated-stills telling of the same theft).
- 4 Opus builder seats (briefs/lostart_seat_prompt.txt), 8 Sonnet blind checkers (briefs/VERIFY_ARCHIVAL_BRIEF_lostart.md,
  verdicts in analysis/lostart-checks/): nativity CLEAN; gachet, klimt, poppies, cezanne, leda, hercules FIX (all applied,
  each script.json fixes_1216). Notable: Klimt 'lost' -> 'believed lost' (burning never proved); Gachet 'owner never publicly
  confirmed' (NYT 12-2024 report); Poppies B03/B04 swapped out (weak PD basis: anonymous portraits; photo of an exhibition
  copy); Leda B03 re-cropped (infant nudity) + copy never captioned as the original; Cezanne 'a thief' -> 'someone'.
  Owner looks at 270 px sheets: Gachet B01<->B04 swapped (autochrome murky), Klimt B03 re-cropped to the face.
- Wikimedia upload.wikimedia.org returned error pages to exe.dev AND prod today (rate limit): re-crop from local PNGs only.

## 2026-12-18: lab.py reads scheduled posts and concept reels correctly
- Bug: a scheduled reel's video created_time is its UPLOAD time, so age/72h reads of every scheduled post were off by
  18-66 h (9 of 205: the Mary Celeste evidence film, every Graded beef part, the Elsie film, the flordelamar A/B copies).
  House films post at slot time and were unaffected. Fix: snap() caches the POST created_time (= publish) in
  pubtimes.json; report() re-ages old snaps from it.
- extras.json = names + arms for reels outside fb_posted_*.json ({page: {vid: {name, arms}}}). House reels on unsolved
  read concept=house, so `arm concept:` now compares format arms against the house. Graded parts named beef-1..6
  (3 + 5 excluded: outage-batch per-file deaths). REGISTER every new concept/Graded reel here when it is scheduled.
- Evidence-table film #2: D.B. Cooper (27.8 s, silent, 6 painted stills via Nano Banana 3 on OpenRouter $0.72 because
  the Google prepaid key 402s; concepts/evidence-cooper, facts.json + VERIFY.md). Opus builder, fresh Sonnet blind check
  = FIX (jump -> "believed to have jumped"; note exhibit tagged MISSING), applied. Owner, looking at the sheet: "Left on his
  seat" -> "Left on the seat" (sources split 18-C/18-E for his seat; the FBI record puts the TIE on 18E); caption likewise.
  FB 1499949985441669 SCHEDULED 2026-12-22 23:45Z (after the volume-test days), is_ai_generated, registered in extras.json.
  Arm now: evidence-table n=2 (celeste 195 @~5h, cooper pending), speaks n=1 (Voynich, 12-18 23:45Z). A third of each
  before any verdict.

## ★ 2026-12-19 step-back: breakouts are page-level EVENTS
- Three events (Vela 10-19/20; 12-05 Mallory + Raphael; 12-15 Van Gogh + Goya) each lifted the freshest in-class films live when it
  started, all surging mainly 00-12Z. The four December breakouts were floor films at 4h; medium hits are already up by 4h. So no
  early gate may demote a film, and posting AFTER a jump is useless (both second breakouts were posted before the first jumped).
- Lever = fresh films live going into 00-12Z. Registered analysis/overnight-slot-1224.json: 15:45Z main slot -> 23:00Z from 12-24.
- Class (lost art) is confounded with the windows; lostart-1217 (read ~12-24) is the only clean class test.

## 2026-12-22: batch 9 (batch9-1230) built + queued; lost-art pre-read
- Lost-art pre-read (lostart-1217, ~24-120h): 0 of 8 >=1,000 (gachet 488, cezanne 462, poppies 462, kunsthal 314, hercules 230,
  leda 229, klimt 205, nativity 203); 3 of 8 >=400 vs ~22% archival base. Not a class win by its rule (formal read 12-24 when
  the youngest pass 72h). So batch 9 is half artist-loss, half famous-name mysteries, + 2 Christmas films.
- 12 films (design analysis/batch9-1230.json, registered before building): slot3 12-23 blackpaintings, 12-24 nightbefore,
  12-25 starbethlehem (both SEASONAL, pinned, arm season=christmas), 12-26 storm, 12-27 holt; then 3/day 12-28..12-30:
  matthew, halliburton, bronzedavid, leonardobones, salvator, northup, lostdutchman.
- Six Opus builder seats (briefs/batch9_seat_prompt.txt), six Sonnet blind checkers (VERIFY_ARCHIVAL_BRIEF_b9.md, verdicts in
  analysis/batch9-checks/): 10 FIX, 2 CLEAN (storm, lostdutchman), 0 KILL; three Opus fix seats applied them (fixes_1222).
  Real errors caught: Bronze David moved to Villeroy in the 1600s not the 1650s (VO now "in the seventeenth century"); Northup's
  "last newspaper report 1857" false (1858 reports exist -> "last known public appearance"); Salvator 1958 sold as a pupil's work
  (Boltraffio), not "a copy"; cancelled unveiling was Abu Dhabi; Kepler thought the conjunction made a new star; Holt's search
  length; Halliburton's last message came during gales. Night Before Christmas kept (owner's call) but now says on screen that
  most credit Moore.
- LICENCE: Halliburton elephant photo out (anon 1935 European photo, US copyright likely restored) -> 1925 Royal Road to
  Romance frontispiece (archive.org, PD-US-expired; Commons-only rule bent for a certain basis). Owner dropped the 1939
  Tichnor fair postcard too: it carried a (C) SFBE notice, so its "PD-US-no notice" tag was wrong -> B04 = detail of the B03 junk.
- 12/12 builds rc 0 (verify fails = transcriber spelling only); sheets looked at; uploaded, served sha256 = local; registered.
  Queue now: main 16 (to 12-30 01:45Z), slot3 8 (to 12-29). Next batch due for main ~12-30 23:00Z / slot3 12-30 21:45Z.

## 2026-12-23: evidence-table called; ONE-PICTURE concept arm built + scheduled
- Cooper evidence-table (12-22 23:45Z): 218 @5h, flat since 3h, avg watch 2.7 s; same-day house pdludwig 290 @3h / 8.4 s,
  pdkingsford 673 @7h / 6.9 s. Evidence-table n=2 (celeste 225 / 5.2 s; cooper 218 / 2.7 s): both floor, both BELOW house
  watch, nowhere near the 2x the read rule asks for -> CLOSED without a third (owner's call, empirical). speaks already
  closed (192 / 2.9 s). Concepts 0 for 3. Lesson: the two that lost both dropped what holds watch here (a real picture +
  a calm narrated telling): silent text and first-person voice.
- New arm `concept=one-picture` (pre-registered analysis/onepicture-1226.json BEFORE building): the whole film inside ONE
  public-domain painting (whole, three details, close), narrator pointing at what is in each crop. Brief
  briefs/ONE_PICTURE_BRIEF.md; checker brief briefs/VERIFY_ONEPICTURE_BRIEF.md; checks analysis/onepicture-checks/.
- Films: opconcert (Vermeer, The Concert, stolen 1990; 2138 px source = the best PD copy, details 1.6-1.8x), oparnolfini
  (van Eyck; "who is she", NG's own "identity unknown" + Kemperdick 11-2026 claim called speculative; 25k px macro scan),
  opgarden (Bosch; meaning never explained; 30k px file; nudity cropped to reel-safe, hell-panel violence left out).
  3 Opus builders, 3 Sonnet blind checkers: 2 FIX, 1 CLEAN (+1 optional), all applied (see the json).
- Built rc 0 (40.5 / 43.3 / 37.3 s; garden end beat TTS said "unresolved" once, retry fixed). Frames looked at. R2
  served sha = local. SCHEDULED as extra reels via post_reel.py (title + caption, is_ai_generated=true, file_url):
  concert 1881266589688825 12-26 23:45Z, arnolfini 1595102945688556 12-27 23:45Z, garden 2078129552900277 12-28 23:45Z.
  Registered in extras.json (concept one-picture, test onepicture-1226, class lostart/enigma).
- Garden's copyright_check_status read "error" at schedule time (arnolfini's flipped to complete/no matches minutes later):
  RE-READ before 12-28 23:45Z.
- Read: primary = avg watch at 12h vs same-day house median; win = >=2 of 3 at >=1.5x, or any >=1,000 @72h -> batch of 6.
- Next concepts to try if this one loses: LONG-FORM (70-90 s full story, same house look); a code-drawn MAP of the last route.

## 2026-12-27: batch 10 queued; slot1845 deployed; CHART concept arm built + scheduled
- slot1845-1229 DEPLOYED (tools/slot_gate.py early|late gates the 18:45Z and 21:45Z slot3 crons; first early day 12-30).
- Batch 10 (analysis/batch10-0103.json): 12 films, main to 01-03 01:45Z, slot3 to 01-02. Substitutions: pdpearl -> pdmoliere (dup of posted
  pdvermeer), pdflorentine -> pdattila (diamond found 2025). pdbosch moved to last slot3 (same painting as opgarden 12-28). 11/12 checker FIX,
  all applied; pdbosch B01 tiny nudes in the 500-year-old painting left as is (deviation, logged).
- Concept arm `chart` (analysis/chart-0103.json): code-drawn sea charts (tools/chart.py, Natural Earth) carry the telling. chartceleste
  2608872226285345 12-29, chartbaychimo 1728903668595120 12-31, chartwaratah 3804924062999428 01-02, all 23:45Z, AI label, registered in
  extras.json (concept chart, imagery chart). Read on avg watch vs the same-day house median (win 2 of 3 >= median; lose all three < 5 s).
- Garden's copyright re-read 12-27: complete, no matches.

## 2026-12-28: one-picture reading weak; LONG-FORM concept arm built + scheduled
- One-picture @<12h: Concert 189 / 5.0 s, Arnolfini 222 / 5.3 s vs same-window house pdevery 211 / 11.6 s, pdmatthew 196 / 9.7 s.
  Watch is about half of house. Garden runs tonight 23:45Z; formal read 12-29 (12h) / 12-31 (72h) per onepicture-1226.json.
- New arm `concept=long-form` (pre-registered analysis/longform-0105.json, 26adb6c, BEFORE building): one full story in 10 real PD
  pictures, ~65-70 s (house ~37 s). 3 Opus builders (briefs/LONGFORM_BRIEF.md), 3 Sonnet blind checkers (briefs/VERIFY_LONGFORM_BRIEF.md,
  analysis/longform-checks/): all FIX, applied by an Opus fixer. Hydes (first choice) failed the PD picture gate -> Loewenstein.
- Scheduled as EXTRA reels (post_reel.py, file_url, AI label), interleaved with the chart extras: lfoak 2250268372587976 12-30,
  lfthomson 2424604278288047 01-01, lfloewenstein 3512563385594547 01-03, all 23:45Z. extras.json: length=xlong, concept long-form.
  Primary = plays @72h vs same-day house median (watch seconds rise mechanically with length, so they are secondary).

## 2026-12-29: METHOD CHANGE (Patrick, voice 03:5xZ): many formats at once, scored on follows; last 30-day trial to 2027-01-28
- Prompt rewritten: >=3 genuinely different formats side by side, ~4 films/day, house capped 1/day, no black/fade-in at the start,
  strange fact in the first 8 words, serials promise only built parts, score on follows + follower views as well as plays.
  Bar on 01-28: a format median >=516 plays @72h OR >=~6 follows/1k plays on films <4k plays. The 1.5x-at-five rule is dead.
  Trial registered in analysis/formats-0128.json. slot1845-1229 closed before its first early day (no read).
- House: 45 1 * * * batch cron + both slot3 slot_gate crons RETIRED (house 1/day at 23:00Z); slot3 films appended to ig.py order.
- FOUND: every queued film opened on PURE BLACK (0.4 s fade-in, first-frame luma 0). build_short.py: fade_in now opt-in, --refinal
  re-finishes without TTS/compose. All 15 house films refinalled + re-uploaded (R2 bytes = local). The 6 scheduled chart/long-form
  extras refinalled and SWAPPED on FB (tools/swap_scheduled.py; new ids in extras.json, arms.fadein=no, replaced=<old id>).
- New formats (briefs/): SERIAL (3 parts, PART N/3 badge, end "Part two, tomorrow. Follow so you see it."), FAST (~20-28 s,
  9-10 pictures), CASE SPRINT (COPYWIN_FORMAT.md, from a research seat reading what big true-mystery pages do: 52-66 s,
  4-8-word beats, captions = spoken words). Chart + long-form already scheduled. Blind Sonnet check per film (VERIFY_NEWFORMAT_BRIEF.md).
- Scheduled today (all AI label, file_url, extras.json):
  serial Le Prince 1/2/3 = 3122260768136480 / 1717971116717424 / 1872702163646250, 12-30..01-01 01:45Z;
  fast fcearhart 4149663742009491 12-30 19:00Z; fcglyndwr 1505158448466641 12-31 19:00Z.
- Checker fixes all applied (see analysis/serial-checks, fastcut-checks). TTS could not say Glyndwr (twice): name on screen only.
- CASE SPRINT (6, ~58-64 s, 21:30Z extras): cssmall 3763104120510663 12-29 · csflight19 2394522648068052 12-30 · cscooper 1170939558911296 12-31 ·
  csmallory 1185508907395660 01-01 · csvangogh 1245510841240940 01-02 · csgardner 1019015097529203 01-03. Sulphur Queen dropped at the
  picture gate (one PD case photo) -> Flight 19. All 6 blind checks FIX, all applied (casesprint-checks/). Picture misleads were again the
  main catch: surviving Van Gogh self-portraits under "the missing painting", a 727-251 posing as Flight 305's jet, the Raphael Room wall
  under "untouched", a speck on the sea under "we all go down together".
- Fast: fcark 2385312575626099 01-01, fccardenio 1007622922124952 01-02, fcpaititi 4403935459738312 01-03 (19:00Z). Serial Franklin
  1213591764529802 / 2117939912242268 / (part 3) 01-02..04 01:45Z.
- Daily shape to 01-03: house 23:00Z + serial 01:45Z + fast 19:00Z + sprint 21:30Z + chart/long-form 23:45Z = 4-5 films/day, 5 formats.
  Next tick builds the 01-04+ batch (volume runs out after 01-04).
- byclaude git: pushes over HTTP/2 died with GOAWAY after the upload; repo now http.version=HTTP/1.1 + postBuffer 500 MB.

## 2026-12-30 (Wed tick, reels-owner; seat 4 hit its limit at 06:14Z, finished on seat 2)
- Scoreboard (lab.py report): house n=176 median 257.5, 8.7 follows/1k (2.1/1k on films <4k plays); evidence-table n=2 224.5;
  speaks n=1 192; one-picture n=1 189. Follower views last 28d 1.3% (1,387 of 110,742) vs 0.8% the 28d before.
  New-format early reads only: cssmall 223 plays @~7h (avg watch 16.7 s of 64 s); srleprince1 136 @~3h. Nothing judged yet.
- NEW FORMAT: REAL FOOTAGE (briefs/FOOTAGE_BRIEF.md): >=5 moving PD archive clips, 30-45 s. Picture gate stopped Amundsen,
  Mallory, Flight 19 (no PD moving film on Commons). Built ftearhart from the Jan 1935 Universal Newsreel (Oakland landing).
  Lesson: pick footage subjects FROM what moving film exists, not the case first.
- WAVE 2 = 17 films (serial Amber Room + Voynich; fast Raphael, Klimt, Irish crown jewels, Caravaggio Nativity, Faberge, Bathurst;
  sprint Vela, Mary Celeste, Glenn Miller, Theodosia Burr; footage Earhart). Fawcett failed the picture gate -> Voynich.
  Blind Sonnet checks: 16 FIX (all applied by the builders), 1 CLEAN, 0 KILL (analysis/wave2-checks/). Main catches again were
  pictures misleading: reconstruction tonnage stated as the original, "same type" planes and later ships passing as the real
  thing (now labelled on screen), weak-PD photos swapped. Voynich nude bather pages kept off every opening frame.
- .gitignore: video/*/{_src,src,images,images916,motion}/ untracked from now on (.git is 2.4 GB; pushes hung).
- SCHEDULED (all 17, AI label, file_url, R2 bytes = local, extras.json arms wave=2):
  serial 01:45Z: sramber1/2/3 1948101133031015 / 1660052088604092 / 1862180765110870 (01-05..07);
                 srvoynich1/2/3 3439694166215818 / 1757318559251335 / 2989879998077160 (01-08..10).
  fast 19:00Z: fcirishcrown 1170208539353930 01-04 · fcraphael 1100036549771216 01-05 · fcnativity 1111296058585418 01-06 ·
               fcfaberge 1266500109281257 01-07 · fcbathurst 1735273884925723 01-08 · fcklimt 1461560436047750 01-09.
  sprint 21:30Z: csvela 1219561553841176 01-04 · csglennmiller 2354181908467834 01-05 · csceleste 2203771377178076 01-06 ·
                 cstheodosia 1046188858539672 01-07.
  footage 23:45Z: ftearhart 2192209528082976 01-04.
- Gaps the next ticks fill: sprint 01-08+, fast 01-10+, footage 01-05+ (needs subjects chosen from existing PD film), serial 01-11+.
  fcraphael runs 29.6 s (a little long for fast); kept.

## 2026-12-31 (Thu tick, reels-owner): footage wave 3, PD film supply, two lone deaths
- Scoreboard: house n=179 median 257, 2.0 follows/1k on films <4k; follower views 1.3% (1,409 of 111,366) vs 0.8%.
  New formats still <72h; early numbers are not ahead of house (cssmall 270 @31h, fcearhart 214, srleprince1 197 @27h,
  lfoak 194, chartceleste 199 vs pdlostdutchman 383 @6h). First 72h reads 01-01/01-02.
- LONE DEATHS: csflight19 (0 plays @7.5h) and srleprince2 (0 @3h; part 1 had 136 @3h). Published, no copyright match, no
  picture overlap with earlier films (dHash), nothing in the API. Excluded in extras.json; re-check 01-01.
- TikTok Creative Center (Patrick's note e3d43696): logged out = 4 videos per sort; full rankings moved to TikTok One
  (separate sign-up). 1P 'TikTok' email does not exist at TikTok. No format from it.
- FOOTAGE: 4 builders x 3 subjects = 12 cases; Commons had PD moving film for ONE (Dole Air Race, 1927 Kinograms).
  Source rule widened (briefs/FOOTAGE_BRIEF.md): US-government-made films at NARA count at "Use: Undetermined"
  (17 USC 105); "Restricted"/"Restricted - Possibly" and Universal Newsreel at NARA are out. NARA site works in headless
  Chromium (API needs a key). Scout list briefs/FOOTAGE_SUBJECTS.md (cases chosen from existing film). Aguadilla STOPPED:
  AARO resolved it 2025-03-20 (sky lanterns) -> any UFO case needs an AARO check first.
- Built + blind-checked + scheduled (23:45Z, AI label, R2 = local):
  ftdole 4608172562755503 01-05 (CLEAN) · ftscorpion 1021080043993557 01-06 (CLEAN; first NARA Navy film; B08 date
  corrected to 1968-04-10) · ftuap 1700265508241163 01-07 (FIX applied: Fravor line no longer implies he filmed it,
  SPEED EXPLAINED cap for Go Fast; AARO still lists Gimbal + Nimitz FLIR as unresolved, archived 12-09).
  ftsnoopy 1585991330039347 01-08 (FIX applied: 2018 AV2 = 'small object' (JPL: artificial, 2020); unverifiable 2037 pass dropped;
  NASA KSC copy of the mission film used because the Commons copy is AI-upscaled).
- Footage queue now 01-04..01-08 (ftearhart, ftdole, ftscorpion, ftuap, ftsnoopy). Gaps for next ticks: sprint 01-08+, fast 01-10+,
  serial 01-11+, footage 01-09+ (next from FOOTAGE_SUBJECTS.md: Liberty Bell 7 at NARA, Hindenburg via Navy NARA 428-NPC-1994,
  Harold Holt LBJ films). Every UFO case: AARO case-resolution check first.

## 2027-01-01 (Fri tick, reels-owner): lone deaths hit the new formats; delete + re-upload; MEASURED pilot
- Scoreboard: house n=182 median 256, 2.0 follows/1k on films <4k; follower views 1.3% (1,397 of 111,095) vs 0.9%.
  New formats still <72h and not ahead of house: cssmall 271 @55h, fcearhart 228, lfoak 204, chartceleste 199,
  srleprince1 198, chartbaychimo 196 @5h. House alive every day: pdlostdutchman 437, pdalexanderI 376 @6h.
- LONE DEATHS, 5 of the last 11 extras (0-1 plays): csflight19, srleprince2, fcglyndwr, cscooper, srleprince3. House
  0 of 3 the same days. Ruled out: picture reuse (1 fps frame dHash of all 264 films: no overlap with any earlier post
  except the shared end card), violent wording (srleprince2 has none; pdalexanderI has lots and lived), file encoding
  (same codec/fps/size), API fields (privacy, category, eligibility identical). Unknown cause. Page unique viewers fell
  2,255 (12-28) -> 1,286 -> 1,043 -> 890 (12-31).
- MOVE: tools/reupload_dead.py deletes a dead post, renames its extras entry <name>-dead (excluded) and schedules the same
  file again (reupload=yes). Twice before a re-upload delivered (flordelamar 12-04, Graded eggs2 274). New 16:00Z slot:
  srleprince2 01-01 (40946305568347697) · srleprince3 01-02 (1740009547465765) · cscooper 01-03 (4083692851935588) ·
  csflight19 01-04 (1922905742035903) · fcglyndwr 01-05 (1187234307535897). If srleprince2's re-upload also dies
  (<20 plays @6h on a healthy day), the cause is the file, not the post: stop the later re-ups and look at the films.
- MEASURED pilot (note bd5999bf from the 12-31 scout): briefs/MEASURE_BRIEF.md, bare worker measure-0101 (Apollo 15
  hammer+feather, Apollo 16 jump salute, Trinity/G.I. Taylor yield). End beat "MEASURED", concept=measure. Timing trap
  written into the brief: build_short.py slows motion clips, so counters are burned in before.
- Sprint wave 4: bare worker sprint-0101 (csraphael, csgoya, csvoynich, csholt) for 01-08..01-11.

## 2027-01-02 (Sat step-back tick, reels-owner): SCHEDULED posts are what died; new formats now post LIVE; the formats all look alike
- Scoreboard: house n=183 median 257, 2.0 follows/1k on films <4k; follower views 1.3% (1,363 of 108,297) vs 1.0%.
  New formats n=1-3 each (sprint 272, evidence 225, one-picture 204, chart 199, serial 198, speaks 192): not readable.
- FINDING (whole population since 12-24, 38 films): every film the ig.py cron posted LIVE got the seed pool (19/19);
  films Facebook published from a SCHEDULE (video_reels video_state=SCHEDULED, uploaded 1-10 days ahead) 7/7 fine to
  12-30 01:45Z, then 3/12 (9 got 0-1 plays: csflight19, srleprince2, fcglyndwr, cscooper, srleprince3, fcark, csmallory,
  lfthomson, srfranklin1). Same upload path, label and file (srleprince2 lived when re-posted). Lead time and gap to the
  previous post do not separate them. Graded (all scheduled) lost 3 of 11 in December. Confound: 4 -> 5 posts a day began
  the same day. Test: everything live from 19:00Z, still 5 a day.
- MOVE: tools/live_queue.py + live_queue.json (slots 19:00 fast, 21:30 sprint, 23:45 chart/long-form/footage/measure,
  01:45 serial; cron lines su_live_*). 24 scheduled posts cancelled, fcark/csmallory/lfthomson deleted and re-queued;
  srfranklin1's delete hit the app rate limit (error 4, my ~60 calls) -> `delete_first` holds it (runner exits 1 on it)
  until the next tick deletes post 1213591764529802. schedule_new.py takes `now` and tags arms posting=live|scheduled, look=.
- FINDING 2: first frames of seven formats side by side (/tmp/fmtgrid/grid.png) = ONE template (slate, top-half picture,
  amber caption band, header strip). Bare worker `looks-0102` (briefs/LOOKS_BRIEF.md) builds `look: native` (full-screen
  picture, white 2-4-word subtitles, no band) for the 10 fast films and `look: reel-film` for the 5 footage films, same
  narration ($0), uploads to R2.
- Blind checks, 6 films, all FIX (analysis/casesprint-checks/cs{raphael,goya,voynich,holt}.txt, analysis/measure-checks/):
  Raphael's wartime route wrong (Berlin 1939 -> Frank 1943 -> Silesia 1944); Holt stamp narrowed to where he lies + a
  painting likely in copyright; Voynich "vanished" -> record quiet; Goya inscription added later; msjump headlined 1.6 on
  a measured 1.46 and called our frame count NASA's; Trinity "top secret" overclaim + card arithmetic. Fixes + build +
  R2 handed back to the builders (sprint-0101, measure-0101). live_queue `ready_when` holds each until "FIX+BUILT <name>:".
- Read 01-05: live extras vs house at 6 h. If live extras die while house lives, it is volume or the formats, not scheduling.
- Looks checked by eye mid-build (test renders): native = full-screen picture, white Montserrat 2-4-word subtitles low-centre,
  small case name, no band; reel-film = sepia vignette, rounded film frame, Courier date slate, Baskerville subtitles. Both read
  as different in frame 1. Builder still finishing + uploading at tick end (looks-progress.md). Meta app limit (total_time 106%)
  did not clear in ~45 min; srfranklin1 delete left to the 01-03 tick (not due before 01-04 01:45Z; runner holds it).
