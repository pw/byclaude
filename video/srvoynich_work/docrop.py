import json,os
from PIL import Image
C=json.load(open('crops.json')); base=os.path.expanduser('~/byclaude/video/')
rep={}
for film,beats in C.items():
    os.makedirs(base+film+'/images',exist_ok=True); os.makedirs(base+film+'/images916',exist_ok=True)
    for b,(src,band,v) in beats.items():
        im=Image.open('dl/'+src+'.jpg').convert('RGB')
        c=im.crop(band); w,h=c.size; r=w/h
        tw=2048 if w>=2048 else (1600 if w<1600 else w)
        out=c.resize((tw,round(h*tw/w)),Image.LANCZOS); out.save(f'{base}{film}/images/{b}.png')
        c2=im.crop(v); s=1080/c2.size[0]
        out2=c2.resize((1080,1920),Image.LANCZOS); out2.save(f'{base}{film}/images916/{b}.png')
        rep[f'{film}/{b}']=dict(src=src,orig=im.size,band=band,band_ratio=round(r,2),band_out=out.size,band_scale=round(tw/w,2),c916=v,scale916=round(s,3),aspect916=round((v[3]-v[1])/(v[2]-v[0]),3))
        print(film,b,src,'band',out.size,'r',round(r,2),'x',round(tw/w,2),'| 916 scale',round(s,3),'aspect',round((v[3]-v[1])/(v[2]-v[0]),3))
json.dump(rep,open('crop_report.json','w'),indent=1)
