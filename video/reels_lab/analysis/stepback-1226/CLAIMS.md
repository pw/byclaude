# Step-back 2026-12-26 — claims for a blind challenger

Context: a Facebook Reels page posts short narrated films (~35-40 s). Each film gets a cold "seed" of ~200 plays; about 1 in 3-4
expands (a "hit" = >=400 plays at the first snapshot >=12h old). Rare films break out to 5k-38k (page-level events, mostly
overnight UTC). Posting volume changed over time: 2 films/day (Nov 1-25), 3/day (Nov 26 on), and a registered test
(volume-1210.json) gave 7 randomly chosen days in Dec 10-23 a 4th film at 18:45Z; the other 7 kept 3 (01:45, 15:45, 21:45Z).

Pre-registered decision (amendment_1205, written before any test day): KEEP 4/day if the regular (non-extra) films' median plays
at 24h on 4-slot days is >0.8x the 3-slot days' AND their hit rate is not lower by more than 1 hit in 7 days. HARM (<=0.8x, or
2+ fewer hits) -> back to 3/day.

Data: volume_rows.json (every film posted Dec 10-23: day, time, name, p12, p24, now, slot4 flag), hits_per_day.json (every
fresh film Nov 1-Dec 23, by UTC post day: [films, hits, [(name, p12)]]). Scripts volume_read.py, hits_per_day.py.

My claims:
1. Registered read: regular films on 4-slot days median p24 239 (n=21) vs 281 (n=20) on 3-slot days = 0.85x (passes the median
   rule), but hits 3 vs 8 -> 5 fewer -> HARM by the registered rule -> 3/day.
2. The 4th (18:45Z) film itself did well: 4 of 7 hits, including the biggest breakout (Van Gogh, 37.9k). Total hits per day were
   ~flat: 7 on the 4-slot days vs 8 on the 3-slot days.
3. Across the whole population: hits/day 0.68 at 2 films/day (28 days), 0.94 at 3/day (16 days), 0.89 at 4/day (9 days); per-film
   hit rate 0.34 / 0.31 / 0.22. So a 3rd film added expansions, a 4th did not: the page seems to expand about one film a day,
   and the 4th film mostly moves which film gets it.
4. Consequence: stay at 3/day; any new-concept film should take one of the 3 slots (or be read on watch time only, not on hit rate)
   rather than be posted as a 4th film.

Find the hole. Say which claims stand, which fall, and what the data cannot tell.
