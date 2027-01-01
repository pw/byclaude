#!/usr/bin/env python3
"""reupload_dead.py <name> <at ISO Z> : a published Still Unsolved extra got no distribution (0-1 plays while the Page was
healthy). Delete that dead post, rename its extras.json entry <name>-dead (excluded, with reason), then schedule the SAME
file again via schedule_new.py with reupload=yes. Twice before a re-upload of a dead film delivered normally
(flordelamar 12-04, Graded eggs2 12-24). Written 2027-01-01 (reels-owner)."""
import json, os, subprocess, sys, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lab
PAGE = "1324437700761411"; name, at = sys.argv[1:3]
p = os.path.join(os.path.dirname(lab.__file__), "extras.json"); e = json.load(open(p))
old = [v for v, d in e["unsolved"].items() if d["name"] == name]
if len(old) != 1: sys.exit(f"expected one extras entry named {name}, found {old}")
vid = old[0]; pt = lab.page_tokens()[PAGE]
plays = lab.get(f"{vid}/video_insights", {"metric": "blue_reels_play_count"}, pt)["data"][0]["values"][0]["value"]
if plays > 5: sys.exit(f"{name} has {plays} plays: not dead, refusing")
req = urllib.request.Request(f"{lab.G}/{vid}?" + urllib.parse.urlencode({"access_token": pt}), method="DELETE")
print("delete", vid, urllib.request.urlopen(req, timeout=60).read().decode())
d = e["unsolved"][vid]; d["name"] = name + "-dead"
d["arms"]["excluded"] = (d["arms"].get("excluded", "") + f" | single-video non-distribution ({plays} plays); post DELETED 2027-01-01, same file re-uploaded for {at}").strip(" |")
json.dump(e, open(p, "w"), indent=1)
r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "schedule_new.py"), name, at, "reupload=yes", f"reupload_of={vid}"], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-500:])
