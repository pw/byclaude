#!/usr/bin/env python3
"""sheet.py out.png files... : contact sheet, each tile 400px tall with filename + size."""
import sys
from PIL import Image, ImageDraw
fs = sys.argv[2:]; tiles = []
for f in fs:
    try: im = Image.open(f).convert('RGB')
    except Exception: continue
    s = 400 / im.height; t = im.resize((max(1, int(im.width * s)), 400))
    c = Image.new('RGB', (t.width, 430), (20, 20, 20)); c.paste(t, (0, 0))
    ImageDraw.Draw(c).text((4, 404), f.split('/')[-1][:40] + f' {im.size}', fill=(255, 255, 0)); tiles.append(c)
rows, row, w = [], [], 0
for t in tiles:
    if w + t.width > 2400 and row: rows.append(row); row, w = [], 0
    row.append(t); w += t.width
if row: rows.append(row)
W = max(sum(t.width for t in r) for r in rows); out = Image.new('RGB', (W, 430 * len(rows)), (0, 0, 0))
for i, r in enumerate(rows):
    x = 0
    for t in r: out.paste(t, (x, 430 * i)); x += t.width
out.save(sys.argv[1])
