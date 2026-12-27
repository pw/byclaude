import sys
from PIL import Image
src,out,x0,y0,x1,y1,w=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8])
im=Image.open(src).convert('RGB').crop((x0,y0,x1,y1))
h=round(w*im.height/im.width); im=im.resize((w,h),Image.LANCZOS); im.save(out)
s=im.copy(); s=s.resize((270,round(270*h/w)),Image.LANCZOS); s.save('/home/exedev/byclaude/video/reels_lab/tmp_b8/'+out.split('/')[-3]+'_'+out.split('/')[-1].replace('.png','_270.png'))
print(out,im.size,round(w/h,2))
