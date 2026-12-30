import sys
from PIL import Image,ImageDraw
src,out=sys.argv[1],sys.argv[2]; maxw=int(sys.argv[3]) if len(sys.argv)>3 else 900
im=Image.open(src).convert('RGB'); W,H=im.size; s=maxw/max(W,H); t=im.resize((int(W*s),int(H*s))); d=ImageDraw.Draw(t)
step=100 if max(W,H)<2000 else 250
for x in range(0,W,step): d.line([(x*s,0),(x*s,H*s)],fill=(255,0,0) if x%(step*5)==0 else (255,160,160),width=1); d.text((x*s+2,2),str(x),fill=(255,0,0))
for y in range(0,H,step): d.line([(0,y*s),(W*s,y*s)],fill=(0,0,255) if y%(step*5)==0 else (160,160,255),width=1); d.text((2,y*s+2),str(y),fill=(0,0,255))
t.save(out)
