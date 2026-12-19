# Step-back 2026-12-19: claims to attack

Context: "Still Unsolved" Facebook Page posts ~3-4 short narrated reels a day (cron slots 01:45, 15:45, 18:45 on some days, 21:45 UTC).
Plays are snapshotted (snaps.jsonl: every 6h at 00/06/12/18Z until ~mid-Nov, then 02:45/08:45/14:45/20:45 + a 1h/4h snap per film).
Every film gets a seed pool of ~200 plays. Goal: more breakouts (>=4-10k lifetime).

Data: dec_films.json (54 films 12-01..12-17, p4h, p12, p24, max), films.json (all films), eligible.json (since 11-01), ../../snaps.jsonl (raw).

## Claims (mine)
1. TWO MECHANISMS. Medium hits (400-1,500 plays) are already >=260-350 by age 1-4h. Breakouts (>=4k) are NOT: all four December
   breakouts (pdmallory 188@5h, pdraphael 219@4h, pdvangogh 213@4h, pdgoya 122@4h) looked like floor films at 4h, then jumped at
   age ~8-11h. Since 12-01: 4 of 36 floor-at-4h films reached >=4k; 0 of 16 early movers did (one early mover reached 1,222).
   Vela (October, 49k) was the same shape: ~1.7k plateau for days, then a jump at day 6-7.
2. CONSEQUENCE: no early signal (1h watch time, 1h plays) can pick breakouts; our planned "watch gate" and "reactive slot when a film
   bursts at 1h" target medium hits, not breakouts. A reactive slot should instead fire on the second-stage jump (>=2,000 plays before age 15h).
3. Breakouts arrive in PAIRS inside one window (12-05: mallory + raphael, posted 4h apart; 12-15: vangogh + goya, posted 7h apart),
   and in each window one or two other live films did not break (pdironmask; pddickinson, pditalia; pddrood rose only to 817).
   Of the four, three are "a famous painter's work that was lost/stolen" and one is Mallory on Everest; all are archival-photo films.
4. I DROPPED: (a) "hot hours of day": the four December jumps were all 02:45-12:00Z, but Vela jumped 18-24Z, so that is 2 events;
   (b) "the 15:45Z slot can't break out" (0/17 vs 5/37 since 12-01, hypergeometric p~0.14; hit rate >=400@24h is ~30% in every slot).

## What I'd do with it (not yet done)
- Keep subject choice leaning to famous lost works / famous photographed vanishings (the pre-registered lostart-1217 read ~12-24 tests it).
- After the volume test ends 12-23: register a reactive rule: when any film passes 2,000 plays before age 15h, post the best queued
  in-class film within the hour (both windows caught a second film posted 4-7h after the first).
