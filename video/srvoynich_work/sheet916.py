import sys,os
from PIL import Image,ImageDraw
base=os.path.expanduser('~/byclaude/video/')
items=[(f,b) for f in sys.argv[1:] for b in sorted(os.listdir(base+f+'/images916'))]
tiles=[]
for f,b in items:
    im=Image.open(base+f+'/images916/'+b).convert('RGB').resize((270,480),Image.LANCZOS)
    ov=Image.new('RGBA',(270,480),(0,0,0,0)); d=ImageDraw.Draw(ov); d.rectangle([0,312,270,480],fill=(0,0,0,130))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); ImageDraw.Draw(im).text((4,4),f[-1]+b[:3],fill=(255,0,0)); tiles.append(im)
c=Image.new('RGB',(276*len(tiles),480),'white')
for i,t in enumerate(tiles): c.paste(t,(i*276,0))
c.save('s916.jpg'); print(c.size)
