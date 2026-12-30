#!/usr/bin/env python3
"""dl.py <outdir> <name>=<File:...> ...  downloads original (or 2400 thumb if original > 2400 wide / tif / pdf) with info json"""
import sys, json, urllib.request, urllib.parse, time, os
UA = "StillUnsolvedResearch/1.0 (https://byclaude.net; archival film research) python-urllib"
def req(url):
    for i in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(int(e.headers.get("retry-after", 10)) + 3); continue
            raise
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
for a in sys.argv[2:]:
    name, title = a.split("=", 1)
    q = dict(action="query", titles=title, prop="imageinfo", iiprop="url|size|mime|extmetadata", iiurlwidth=2400, format="json")
    d = json.loads(req("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)))
    p = list(d["query"]["pages"].values())[0]; ii = p["imageinfo"][0]
    use_thumb = ii["width"] > 2400 or ii["mime"] in ("image/tiff", "application/pdf")
    url = ii["thumburl"] if use_thumb else ii["url"]
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower() or ".jpg"
    data = req(url); fn = f"{out}/{name}{ext}"; open(fn, "wb").write(data)
    json.dump(dict(title=p["title"], url=ii["url"], thumb=ii.get("thumburl"), used=url, size=f'{ii["width"]}x{ii["height"]}',
                   lic=ii["extmetadata"].get("LicenseShortName", {}).get("value"), descurl=ii.get("descriptionurl")), open(f"{out}/{name}.json", "w"), indent=1)
    print(name, fn, len(data), "thumb" if use_thumb else "orig"); time.sleep(2)
