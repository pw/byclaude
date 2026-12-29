#!/usr/bin/env python3
"""swap_scheduled.py <name> <old_video_id> <at ISO> : re-schedule a rebuilt su film in place of an already-scheduled
Still Unsolved reel. Posts the new one FIRST (post_reel.py --url, AI label), then deletes the old scheduled video,
then moves the extras.json entry to the new id. Written 2026-12-29 (reels-owner) for the no-fade-in rebuilds."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.expanduser("~/byclaude/video/reels_lab")); import lab
PAGE = "1324437700761411"; G = "https://graph.facebook.com/v21.0"
name, old, at = sys.argv[1:4]
V = os.path.expanduser(f"~/byclaude/video"); mp4 = f"{V}/shorts/short-su-{name}.mp4"
url = f"https://byclaude-video-review.pw3.workers.dev/m/short-su-{name}.mp4"
r2 = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{size_download}", url], capture_output=True, text=True).stdout
if int(r2 or 0) != os.path.getsize(mp4): sys.exit(f"R2 copy differs from local ({r2} vs {os.path.getsize(mp4)})")
title = open(f"{V}/{name}/title.txt").read().strip()
out = subprocess.run(["python3", os.path.expanduser("~/HowWeMet/reels/post_reel.py"), PAGE, mp4, "--caption-file",
                      f"{V}/{name}/caption.txt", "--title", title, "--at", at, "--url", url], capture_output=True, text=True).stdout
line = out.strip().splitlines()[-1] if out.strip() else "{}"
res = json.loads(line); new = res.get("video_id")
ph = (res.get("status") or {}).get("publishing_phase", {})
if not new or ph.get("publish_status") != "scheduled": sys.exit(f"NEW POST NOT SCHEDULED, old kept: {line[:500]}")
pt = lab.page_tokens()[PAGE]
d = subprocess.run(["curl", "-sS", "-X", "DELETE", f"{G}/{old}?access_token={pt}"], capture_output=True, text=True).stdout
p = os.path.expanduser("~/byclaude/video/reels_lab/extras.json"); e = json.load(open(p))
ent = e["unsolved"].pop(old); ent.setdefault("arms", {})["fadein"] = "no"; ent["replaced"] = old
e["unsolved"][new] = ent; json.dump(e, open(p, "w"), indent=1)
print(json.dumps({"name": name, "new": new, "old_deleted": d.strip()[:80], "at": ph.get("publish_time"),
                  "copyright": (res.get("status") or {}).get("copyright_check_status", {}).get("status")}))
