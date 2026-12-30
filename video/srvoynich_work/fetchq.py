import json,sys,subprocess,urllib.parse,time,os
# lines "File:X|out"; fetch original if w<=4000 else 3840px thumb
for line in open(sys.argv[1]):
    line=line.strip()
    if not line: continue
    t,out=line.split('|')
    if os.path.exists(out) and b'html' not in open(out,'rb').read(200).lower() and os.path.getsize(out)>10000: print('have',out); continue
    q="action=query&prop=imageinfo&iiprop=url|size&iiurlwidth=3840&titles="+urllib.parse.quote(t)
    d=json.loads(subprocess.run(["./capi.sh",q],capture_output=True,text=True).stdout)
    ii=list(d['query']['pages'].values())[0]['imageinfo'][0]
    u=(ii['url'] if ii['width']<=4000 else ii['thumburl']).split('?')[0]
    print(t,ii['width'],ii['height'],u,flush=True)
    for k in range(6):
        subprocess.run(["ssh","-i",os.path.expanduser("~/.ssh/hetzner_prod"),"deploy@100.103.211.37",f"curl -sL -A 'ArchiveImageLookup/1.0 (low-volume licence checks)' '{u}'"],stdout=open(out,'wb'))
        if b'html' not in open(out,'rb').read(200).lower(): break
        time.sleep(40)
    print(subprocess.run(['file',out],capture_output=True,text=True).stdout,flush=True)
    time.sleep(25)
