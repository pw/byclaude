# Evidence table #2 (D. B. Cooper) truth table

Every line rests on a fact in `facts.json` (claim + sources, read 2026-12-18). fbi.gov is bot-walled from here
(Cloudflare challenge on exe.dev and Hetzner), so FBI wording comes from fbi.gov search snippets and from FBI Vault
quotes reproduced in Wikipedia's citations; every fact also has a second source (HistoryLink, History.com, KIRO 7,
HowStuffWorks, Wikipedia). Walls: no suspect named, pictured or hinted; the flight attendant and the boy are unnamed.

| on screen | fact(s) | status |
|---|---|---|
| 24 NOVEMBER 1971 · PORTLAND, OREGON / A man buys a ticket. / Cash. One way. / The name he gives: Dan Cooper. | date_place, cash_oneway_name | OK ("D. B." was a reporter's error; the ticket said Dan Cooper) |
| EXHIBIT 1 THE NOTE (MISSING) / "I have a bomb." / He took the note back. | note, note_back | OK (quote = the part every source agrees on; HistoryLink: "said, in part, 'I have a bomb'"; Schaffner returned it to him, so investigators never examined it) |
| EXHIBIT 2 THE DEMAND / $200,000 in twenties. / And four parachutes. | demand | OK (10,000 $20 bills) |
| EXHIBIT 3 SEAT 18-E / A black clip-on tie. / Left on the seat. | tie | OK (owner 12-18: "his seat" -> "the seat", since some sources put him in 18-C; the FBI record puts the tie on 18E) (FBI Vault: "On the seat numbered 18E a black clip-on tie was observed"; the painted clip with a pearl is generic) |
| EXHIBIT 4 THE REAR STAIRS / Lowered in flight. / At night, over southwest Washington, he is believed to have jumped. | stairs_night, jumped_sw_wa | OK ("believed" = the record's hedge: nobody saw the jump and the drop zone was never confirmed; ~8 pm in late November = night). Rain deliberately NOT claimed: the FBI's own agents disagree (Carr 2007 "in the rain"; Milnes 1976 "a clear night") |
| EXHIBIT 5 THE RIVERBANK / February 1980. / A boy, eight, digs up $5,800 on the Columbia River. / The serial numbers match. | money_1980 | OK ($5,800 = FBI, HistoryLink, KIRO, History.com; 290 x $20. Wikipedia's prose says $6,000 but its own packet count is $5,800. "Digs up": he raked the sand to make a campfire and uncovered the packets) |
| D. B. Cooper / Flight 305 · 1971 / STILL UNSOLVED / He was never identified. / The rest of the money was never found. / Painted illustrations, not records. | never_identified, rest_never_found, fbi_2016 | OK (FBI suspended active investigation July 2016; not solved) |

Caption: every sentence maps to the same facts (date_place, cash_oneway_name, note, note_back, demand, stairs_night,
jumped_sw_wa with "believed", reno_gone, tie, money_1980, rest_never_found, never_identified, fbi_2016). The airline is
named only in caption text; no airline logo or marking is painted anywhere.

Pictures: generic 1971 objects painted as illustrations, not the case's real artifacts (the end card says so). No
painted lettering/numbers/logos: checked at full size. The ticket's coupon has blank form lines only. The 1980 bills
were softened in code (median + blur on the bundle tops) so no glyph-like marks survive; earlier river versions with
"1"s and "UNITED STATES" painted on them were rejected (`art/rejected/`). The stairs painting is a stylised cut-away of
a rear airstair, not a drawing of N467US; its paper margin was painted out (edit) and cropped.

Text placement: `python3 render.py lowest` = lowest text pixel 1519 of 1920 = 0.791 H (under the 0.80 H line).

Image spend: `spend.jsonl` (Google prepaid key 402 again, so the same model, gemini-nano-banana-3, via OpenRouter into
the same ledger + cap; see gen.py / edit.py).

## Blind check (2026-12-18, fresh Sonnet seat; given only the frame sheet, the on-screen text and the caption)
Verdict: **FIX**. Every fact held: cash, one-way ticket, "Dan Cooper"; the note and its return; $200,000 in $20s + four
parachutes; tie on 18-E; rear stairs in flight around 8 pm; Reno landing; $5,800 found 10 Feb 1980 by an 8-year-old at
Tena Bar with serials matching; FBI stopped active investigation July 2016; never identified; rest never found. No
painted lettering/logos, no anachronism, no real person, no suspect named or hinted.
Applied (rebuilt):
1. Stairs sub-line stated the jump as fact; nobody saw it. "At night, somewhere over southwest Washington, he jumped."
   -> "At night, over southwest Washington, he is believed to have jumped." (matches the caption's "believed").
2. A note painted on the seat under an "EXHIBIT" tag reads as surviving evidence, against "He took the note back."
   Tag -> "EXHIBIT 1 THE NOTE (MISSING)": the picture stays as an illustration of the moment; the tag now says the
   note itself was never recovered for investigators to examine.
Declined (optional nits):
- Parachutes painted as sage-green military-style packs: the FBI Vault describes the missing back pack as an NB-6 (Navy
  Back Pack), sage green, so the look is close enough for an illustration of generic 1971 gear; no claim on screen.
- Bills "look closer to $1s": no denomination is legible (faces softened in code); the text says $5,800 and the
  bundles are an illustration. Not worth a regen.
- Rusted stairwell "looks decayed for 1971": stylistic; the end card says painted illustrations.
Also noted by the checker: some older sources give seat 18-C; 18-E is the FBI Vault reading (quoted in Wikipedia), kept.
