#!/usr/bin/env python3
"""labels.py <film dir>: burns each plan beat's "label" (stand-in note) small and plain into the top of images916/Bxx.png:
white IBM Plex Mono on a dark band at y~140-196, under the builder's kicker line (y 82-110), far out of the bottom 35%.
Run AFTER build_images.py (which rewrites images916). Also refreshes the /tmp/<film>_270.png sheet entries."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(sys.argv[1]).resolve(); plan = json.load(open(D / "plan.json"))
f = ImageFont.truetype(str(Path.home() / "byclaude/video/fonts/IBMPlexMono-SemiBold.ttf"), 30)
n = 0
for b in plan["beats"]:
    if not b.get("label"): continue
    p = D / "images916" / f"{b['img']}.png"; im = Image.open(p).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    tw = d.textlength(b["label"], font=f); x0 = (im.width - tw) / 2 - 22
    d.rectangle([x0, 140, x0 + tw + 44, 196], fill=(8, 10, 14, 215))
    d.text((im.width / 2, 168), b["label"], font=f, fill=(255, 255, 255, 255), anchor="mm")
    Image.alpha_composite(im, ov).convert("RGB").save(p); n += 1
print("labels burned:", n)
