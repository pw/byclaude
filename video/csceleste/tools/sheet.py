#!/usr/bin/env python3
import sys
from PIL import Image, ImageDraw
fs=sys.argv[2:]; W=400; cols=4
ims=[]
for f in fs:
    im=Image.open(f).convert("RGB"); im.thumbnail((W,W)); ims.append((f,im))
rows=(len(ims)+cols-1)//cols
S=Image.new("RGB",(cols*W,rows*(W+20)),(40,40,40)); d=ImageDraw.Draw(S)
for i,(f,im) in enumerate(ims):
    x=(i%cols)*W; y=(i//cols)*(W+20); S.paste(im,(x,y)); d.text((x+4,y+W+4),f.split('/')[-1],fill=(255,255,0))
S.save(sys.argv[1])
