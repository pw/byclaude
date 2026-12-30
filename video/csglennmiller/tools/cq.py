#!/usr/bin/env python3
"""cq.py search <query> [n]  |  cq.py info <File:...> ..."""
import sys, json, urllib.request, urllib.parse, time, re
UA = "StillUnsolvedResearch/1.0 (https://byclaude.net; archival film research) python-urllib"
def get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    for i in range(6):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40)
            return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(int(e.headers.get("retry-after", 10)) + 2); continue
            raise
    raise SystemExit("429 forever")
def strip(s): return re.sub(r"<[^>]+>", "", s or "").strip()[:160]
cmd = sys.argv[1]
if cmd == "search":
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    d = get(dict(action="query", generator="search", gsrsearch=sys.argv[2], gsrnamespace=6, gsrlimit=n, prop="imageinfo", iiprop="size|extmetadata", format="json"))
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = p["imageinfo"][0]; em = ii.get("extmetadata", {})
        print(f'{p["title"]} | {ii["width"]}x{ii["height"]} | {em.get("LicenseShortName",{}).get("value")} | {strip(em.get("DateTimeOriginal",{}).get("value"))}')
else:
    for t in sys.argv[2:]:
        d = get(dict(action="query", titles=t, prop="imageinfo|templates", tllimit=50, iiprop="url|size|extmetadata", iiurlwidth=2400, format="json"))
        for p in d["query"]["pages"].values():
            if "imageinfo" not in p: print(t, "MISSING"); continue
            ii = p["imageinfo"][0]; em = ii["extmetadata"]
            tpl = [x["title"].replace("Template:", "") for x in p.get("templates", []) if re.search(r"PD|CC|Cc-zero|Public|copyright|License|PD-", x["title"], re.I)]
            print(json.dumps(dict(title=p["title"], size=f'{ii["width"]}x{ii["height"]}', lic=em.get("LicenseShortName",{}).get("value"), url=ii["url"], thumb=ii.get("thumburl"),
                  desc=strip(em.get("ImageDescription",{}).get("value")), artist=strip(em.get("Artist",{}).get("value")), date=strip(em.get("DateTimeOriginal",{}).get("value")),
                  credit=strip(em.get("Credit",{}).get("value")), tpl=tpl[:12]), ensure_ascii=False))
        time.sleep(1)
