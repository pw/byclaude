#!/usr/bin/env python3
"""schedule_new.py <name> <at ISO Z | now> [key=value ...] : schedule a built Still Unsolved film (short-su-<name>.mp4, already
on R2) as a reel via post_reel.py (file_url, AI label) and register it in extras.json with arms from the su json
(concept/series/part/voice/frame) + extras. Refuses if the R2 copy differs from local or the post isn't 'scheduled'.
Written 2026-12-29 (reels-owner, formats-0128)."""
import json, os, subprocess, sys
PAGE = "1324437700761411"; V = os.path.expanduser("~/byclaude/video")
name, at = sys.argv[1:3]; extra = dict(kv.split("=", 1) for kv in sys.argv[3:])
mp4 = f"{V}/shorts/short-su-{name}.mp4"; url = f"https://byclaude-video-review.pw3.workers.dev/m/short-su-{name}.mp4"
r2 = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{size_download}", url], capture_output=True, text=True).stdout
if int(r2 or 0) != os.path.getsize(mp4): sys.exit(f"R2 copy differs from local ({r2} vs {os.path.getsize(mp4)})")
su = json.load(open(f"{V}/shorts/su-{name}.json"))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout)
if dur >= 89.5: sys.exit(f"too long for a reel: {dur:.1f}s")
out = subprocess.run(["python3", os.path.expanduser("~/HowWeMet/reels/post_reel.py"), PAGE, mp4, "--caption-file", f"{V}/{name}/caption.txt",
                      "--title", open(f"{V}/{name}/title.txt").read().strip()] + ([] if at == "now" else ["--at", at]) + ["--url", url],
                     capture_output=True, text=True).stdout
res = json.loads(out.strip().splitlines()[-1]); vid = res.get("video_id")
ph = (res.get("status") or {}).get("publishing_phase", {})
want = "published" if at == "now" else "scheduled"  # live posting since 2027-01-02: scheduled reels stopped getting reach 12-30
if not vid or ph.get("publish_status") != want: sys.exit(f"NOT {want.upper()}: {json.dumps(res)[:500]}")
arms = {"topic": "unsolved", "origin": "fresh", "format": "reel", "imagery": "archival", "test": "formats-0128", "fadein": "no",
        "concept": su.get("concept", "house"), "frame": su.get("frame", "band"),
        "voice": "female" if su.get("voice") == "Ara" else "male", "end": "stamp" if su["beats"][-1]["vo"].startswith("Still") else "next-part",
        "length": "short" if dur < 30 else ("long" if dur < 60 else "xlong")}
for k in ("series", "part"):
    if k in su: arms[k] = su[k]
arms["posting"] = "live" if at == "now" else "scheduled"
arms["look"] = su.get("look", "house")  # 2027-01-02: native / reel-film looks (briefs/LOOKS_BRIEF.md)
arms.update(extra)
p = f"{V}/reels_lab/extras.json"; e = json.load(open(p)); e["unsolved"][vid] = {"name": name, "arms": arms}
json.dump(e, open(p, "w"), indent=1)
print(json.dumps({"name": name, "video_id": vid, "at": ph.get("publish_time"), "dur": round(dur, 1),
                  "copyright": (res.get("status") or {}).get("copyright_check_status", {}).get("status"), "arms": arms}))
