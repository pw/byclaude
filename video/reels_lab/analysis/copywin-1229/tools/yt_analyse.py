# analyse a captured video dir: transcript, estimated cuts (big frame-to-frame change), contact sheet
import json,sys,os,glob,re
from PIL import Image, ImageChops, ImageStat, ImageDraw
D=sys.argv[1]
cap=os.path.join(D,"cap.json3")
if os.path.exists(cap):
    d=json.load(open(cap)); words=[]
    for e in d.get("events",[]):
        s=''.join(x.get('utf8','') for x in e.get('segs',[]) ).replace('\n',' ').strip()
        if s: words.append((e['tStartMs']/1000,s))
    txt=' '.join(s for _,s in words)
    open(os.path.join(D,"transcript.txt"),"w").write('\n'.join(f"{t:6.1f} {s}" for t,s in words))
    print("WORDS",len(txt.split())); print("FIRST10s:", ' '.join(s for t,s in words if t<10)[:400])
fs=sorted(glob.glob(os.path.join(D,"f*.jpg")))
ts=[float(re.search(r'_(\d+\.\d+)\.jpg',f).group(1)) for f in fs]
prev=None; cuts=[]; ims=[]
for f,t in zip(fs,ts):
    im=Image.open(f).convert("L").resize((54,96))
    if prev is not None:
        diff=ImageStat.Stat(ImageChops.difference(im,prev)).mean[0]
        if diff>28: cuts.append(t)
    prev=im; ims.append((t,Image.open(f)))
dur=ts[-1] if ts else 0
print(f"DUR~{dur:.1f}s frames {len(fs)} big-changes {len(cuts)} => ~{dur/(len(cuts)+1):.1f}s per shot (lower bound on cut rate at ~0.8s sampling)")
print("CUTS", [round(c,1) for c in cuts])
# contact sheet: every frame, 10 per row, small
W,H=ims[0][1].size; s=0.4; w,h=int(W*s),int(H*s); cols=12
rows=(len(ims)+cols-1)//cols
sheet=Image.new("RGB",(cols*w,rows*(h+14)),"white"); dr=ImageDraw.Draw(sheet)
for k,(t,im) in enumerate(ims):
    x=(k%cols)*w; y=(k//cols)*(h+14)
    sheet.paste(im.resize((w,h)),(x,y)); dr.text((x+2,y+h),f"{t:.1f}",fill="black")
sheet.save(os.path.join(D,"sheet.jpg"),quality=70)
print("sheet",sheet.size)
