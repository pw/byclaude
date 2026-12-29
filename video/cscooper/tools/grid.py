#!/usr/bin/env python3
"""grid.py src out [maxw]: source with a labelled pixel grid every 10% (coords in source px)."""
import sys
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size
mw = int(sys.argv[3]) if len(sys.argv) > 3 else 1400; s = min(1, mw / W)
t = im.resize((int(W * s), int(H * s))); d = ImageDraw.Draw(t)
for i in range(1, 10):
    x = int(W * i / 10 * s); y = int(H * i / 10 * s)
    d.line([(x, 0), (x, t.height)], fill=(255, 0, 0)); d.line([(0, y), (t.width, y)], fill=(255, 0, 0))
    d.text((x + 2, 2), str(int(W * i / 10)), fill=(255, 255, 0)); d.text((2, y + 2), str(int(H * i / 10)), fill=(255, 255, 0))
t.save(sys.argv[2]); print(W, H)
