#!/usr/bin/env python3
"""register_batch.py <analysis/batchN.json> [--films a,b,c] [--dry-run]

Registers built + blind-checked archival films from a pre-registered batch design into the Still Unsolved queue:
  captions_unsolved.json  {name: {"reels": caption.txt}}
  titles_unsolved.json    {name: title.txt}
  arms.json["unsolved"]   {name: arms}
  slot3.json / slot4.json films (slot kind read from the design's slot label)
  ig.py PROFILES["unsolved"]["order"] for main-slot films (appended, in design order)
Only films whose short-su-<name>.mp4 exists AND serves from R2 are registered (a caption makes a film postable).
Backups of every touched file go to /tmp/reg-<batch>/ first. Written 2026-12-10 (the 12-09 helper lived in /tmp).
"""
import json, os, re, shutil, subprocess, sys

V = os.path.expanduser("~/byclaude/video")
R = f"{V}/reels_lab"
IG = os.path.expanduser("~/FeelBetterBot.com/marketing/ig/ig.py")
KIND = {}  # optional per-film override via design["kinds"]

def served(name):
    k = f"short-su-{name}.mp4"
    out = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-r", "0-0",
                          f"https://byclaude-video-review.pw3.workers.dev/m/{k}"], capture_output=True, text=True).stdout
    return out == "206"

def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    only = None
    if "--films" in args: only = set(args[args.index("--films") + 1].split(","))
    design_path = [a for a in args if a.endswith(".json")][0]
    d = json.load(open(design_path))
    batch = d["name"]
    kinds = d.get("kinds", {})
    films = [s for s in d["slots"] if not only or s["film"] in only]
    ok = []
    for s in films:
        n = s["film"]
        if not os.path.exists(f"{V}/shorts/short-su-{n}.mp4"): print(f"SKIP {n}: not built"); continue
        if not served(n): print(f"SKIP {n}: not served from R2"); continue
        ok.append(s)
    if not ok: sys.exit("nothing to register")
    bk = f"/tmp/reg-{batch}"; os.makedirs(bk, exist_ok=True)
    files = ["captions_unsolved.json", "titles_unsolved.json", "arms.json", "slot3.json", "slot4.json"]
    for f in files: shutil.copy(f"{R}/{f}", f"{bk}/{f}.bak")
    shutil.copy(IG, f"{bk}/ig.py.bak")
    caps = json.load(open(f"{R}/captions_unsolved.json")); titles = json.load(open(f"{R}/titles_unsolved.json"))
    arms = json.load(open(f"{R}/arms.json")); s3 = json.load(open(f"{R}/slot3.json")); s4 = json.load(open(f"{R}/slot4.json"))
    main_films = []
    for s in ok:
        n = s["film"]
        caps[n] = {"reels": open(f"{V}/{n}/caption.txt").read().strip()}
        t = open(f"{V}/{n}/title.txt").read().strip() if os.path.exists(f"{V}/{n}/title.txt") else ""
        if s.get("title") == "yes" and t: titles[n] = t
        arms.setdefault("unsolved", {})[n] = {"end": "stamp", "topic": "unsolved", "origin": "fresh", "frame": "band",
            "format": "reel", "length": "long", "imagery": "archival", "hook": "detail", "test": batch,
            "kind": kinds.get(n, "anomaly"), "voice": s["voice"], "title": s.get("title", "yes")}
        if "(slot3)" in s["slot"]:
            if n not in s3: s3.append(n)
        elif "(slot4)" in s["slot"]:
            if n not in s4["films"]: s4["films"].append(n)
            day = s["slot"][:10]
            if day not in s4["days"]: s4["days"].append(day); s4["days"].sort()
        else:
            main_films.append(n)
    src = open(IG).read()
    m = re.search(r'(PROFILES\["unsolved"\] = dict\(.*?order=\[)(.*?)(\]\))', src, re.S)
    if not m: sys.exit("could not find the unsolved order list in ig.py")
    have = set(re.findall(r'"([a-z0-9]+)"', m.group(2)))
    add = [n for n in main_films if n not in have]
    if add:
        line = (f'\n                       # {batch} (reels_lab/{os.path.relpath(design_path, R)}): main films in slot order\n'
                f'                       ' + ", ".join(f'"{n}"' for n in add))
        body = m.group(2)
        # insert before a trailing comment on the last line, if any, by appending after the last quoted name
        last = max(body.rfind('"'), 0)
        body = body[:last + 1] + "," + line + body[last + 1:]
        src = src[:m.start(2)] + body + src[m.end(2):]
    print(f"register {batch}: {len(ok)} films; main {main_films}; slot3 += {[s['film'] for s in ok if '(slot3)' in s['slot']]}; "
          f"slot4 += {[s['film'] for s in ok if '(slot4)' in s['slot']]}; backups {bk}")
    if dry: return
    json.dump(caps, open(f"{R}/captions_unsolved.json", "w"), indent=1, ensure_ascii=False)
    json.dump(titles, open(f"{R}/titles_unsolved.json", "w"), indent=1, ensure_ascii=False)
    json.dump(arms, open(f"{R}/arms.json", "w"), indent=1, ensure_ascii=False)
    json.dump(s3, open(f"{R}/slot3.json", "w"), indent=1 if open(f"{bk}/slot3.json.bak").read().startswith("[\n") else None)
    json.dump(s4, open(f"{R}/slot4.json", "w"), indent=1)
    open(IG, "w").write(src)
    r = subprocess.run(["python3", "-c", f"import ast;ast.parse(open('{IG}').read())"], capture_output=True, text=True)
    if r.returncode: shutil.copy(f"{bk}/ig.py.bak", IG); sys.exit("ig.py no longer parses; restored backup:\n" + r.stderr)
    print("written; now run the three dry runs (main/--slot3/--slot4) and read the order")

if __name__ == "__main__":
    main()
