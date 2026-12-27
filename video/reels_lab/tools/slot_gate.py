#!/usr/bin/env python3
"""slot_gate.py early|late : exit 0 if the slot3 film should post at this time today, else 1.
analysis/slot1845-1229.json: on its early_days slot3 posts at 18:45Z ('early'); on every other day at 21:45Z ('late').
Outside the test window (before first day / after last day) 'late' always posts and 'early' never does."""
import json, sys, datetime, os
d = json.load(open(os.path.expanduser("~/byclaude/video/reels_lab/analysis/slot1845-1229.json")))
today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
early_today = today in set(d["early_days"])
want = sys.argv[1]
ok = early_today if want == "early" else not early_today
print(f"slot_gate {want}: {today} early_day={early_today} -> {'POST' if ok else 'skip'}")
sys.exit(0 if ok else 1)
