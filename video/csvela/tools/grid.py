#!/usr/bin/env python3
"""grid.py src out [step]: thumbnail with source-pixel gridlines labelled"""
import sys
from PIL import Image, ImageDraw
im=Image.open(sys.argv[1]).convert("RGB"); step=int(sys.argv[3]) if len(sys.argv)>3 else 200
W,H=im.size; s=900/max(W,H); t=im.resize((int(W*s),int(H*s))); d=ImageDraw.Draw(t)
for x in range(0,W,step): d.line([(x*s,0),(x*s,H*s)],fill=(255,0,0)); d.text((x*s+2,2),str(x),fill=(255,255,0))
for y in range(0,H,step): d.line([(0,y*s),(W*s,y*s)],fill=(0,200,255)); d.text((2,y*s+2),str(y),fill=(0,255,0))
t.save(sys.argv[2])
