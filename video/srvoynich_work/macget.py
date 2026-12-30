import hashlib,sys,subprocess,urllib.parse,os,time
# macget.py "File:Name" out [thumbwidth]  -- fetch via the home Mac (plain GET, streamed, nothing stored there)
t,out=sys.argv[1],sys.argv[2]; tw=sys.argv[3] if len(sys.argv)>3 else None
n=t.replace('File:','').replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
u=f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}" if not tw else f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{tw}px-{q}"
for k in range(4):
    with open(out,'wb') as f:
        subprocess.run(["ssh","-n","-o","BatchMode=yes","pw@100.109.213.90",f"curl -sL -A 'Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/120 Safari/537.36' '{u}'"],stdout=f)
    if b'html' not in open(out,'rb').read(300).lower() and os.path.getsize(out)>5000: break
    time.sleep(15)
print(u); print(subprocess.run(['file',out],capture_output=True,text=True).stdout.strip())
