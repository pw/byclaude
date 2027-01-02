#!/usr/bin/env python3
"""live_queue.py run <slot> | show : post the next Still Unsolved new-format film LIVE at its slot time.

Why (2027-01-02, reels-owner): from 12-30 19:00Z, 9 of the 12 new-format films that Facebook published from a
schedule (video_state=SCHEDULED, uploaded days ahead) got 0-1 plays, while all 9 house films posted live by the
ig.py cron at slot time got normal reach (190-444). Same upload path (video_reels + file_url + AI label); the only
difference is SCHEDULED vs PUBLISHED. So the new formats now post live: cron calls `run HH:MM` at each slot.

live_queue.json: {"slots": {"19:00": [name, ...], ...}, "posted": {name: {"vid":..., "at":...}}}
`run` posts the first name in that slot's list that is not in "posted", via schedule_new.py <name> now.
Guard: refuses if this slot already posted in the last 6 hours (a cron double-fire). Exit 0 posted / nothing due,
1 post failed (the name stays queued, the next run retries it), 2 CANNOT SEE (queue unreadable).
"""
import datetime as dt, json, os, subprocess, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = os.path.join(HERE, "live_queue.json")


def load():
    try: return json.load(open(Q))
    except Exception as ex: print(f"CANNOT SEE {Q}: {ex}"); sys.exit(2)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    q = load(); now = dt.datetime.now(dt.timezone.utc)
    if cmd == "show":
        for slot, names in sorted(q["slots"].items()):
            left = [n for n in names if n not in q["posted"]]
            print(f"{slot}: {len(left)} left: {' '.join(left)}")
        return
    slot = sys.argv[2]
    recent = [p for p in q["posted"].values() if p.get("slot") == slot
              and now - dt.datetime.fromisoformat(p["at"]) < dt.timedelta(hours=6)]
    if recent: print(f"{now:%F %H:%M}Z slot {slot}: already posted {recent[-1]} within 6h, skipping"); return
    def ready(n):  # "ready_when": {name: [file, marker]}: held until a builder writes the marker (its fixes are in)
        w = q.get("ready_when", {}).get(n)
        if not w: return True
        try: return w[1] in open(os.path.expanduser(w[0])).read()
        except Exception: return False
    waiting = [n for n in q["slots"].get(slot, []) if n not in q["posted"] and not ready(n)]
    left = [n for n in q["slots"].get(slot, []) if n not in q["posted"] and ready(n)]
    if waiting: print(f"{now:%F %H:%M}Z slot {slot}: not ready yet (skipped): {' '.join(waiting)}")
    if not left: print(f"{now:%F %H:%M}Z slot {slot}: queue empty"); return
    name = left[0]
    if name in q.get("delete_first", {}):  # its dead scheduled copy is still on the Page: a second copy would read as a repost
        print(f"{now:%F %H:%M}Z slot {slot}: HELD {name}: delete dead post {q['delete_first'][name]} first"); sys.exit(1)
    extra = q.get("extras", {}).get(name, {})
    r = subprocess.run([sys.executable, os.path.join(HERE, "tools", "schedule_new.py"), name, "now"]
                       + [f"{k}={v}" for k, v in extra.items()], capture_output=True, text=True)
    out = (r.stdout.strip().splitlines() or [""])[-1]
    if r.returncode != 0 or '"video_id"' not in out:
        print(f"{now:%F %H:%M}Z slot {slot}: POST FAILED {name}: {out[:300]} {r.stderr.strip()[-300:]}"); sys.exit(1)
    q = load()  # re-read: schedule_new.py took time
    q["posted"][name] = {"vid": json.loads(out)["video_id"], "at": now.isoformat(timespec="seconds"), "slot": slot}
    json.dump(q, open(Q + ".tmp", "w"), indent=1); os.replace(Q + ".tmp", Q)
    print(f"{now:%F %H:%M}Z slot {slot}: posted {name} {out[:200]}")


if __name__ == "__main__":
    main()
