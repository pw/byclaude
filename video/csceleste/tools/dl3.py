#!/usr/bin/env python3
"""dl3.py <outdir> <width|0> <key>=<File:...> ...  thumb (width) or original via md5 path; validates image; retries slowly"""
import sys, hashlib, urllib.parse, subprocess, time, shlex, os
from PIL import Image
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
out=sys.argv[1]; W=int(sys.argv[2])
def ok(f):
    try: Image.open(f).verify(); return True
    except Exception: return False
for kv in sys.argv[3:]:
    k,t=kv.split("=",1); n=t.split(":",1)[1].replace(" ","_"); h=hashlib.md5(n.encode()).hexdigest(); q=urllib.parse.quote(n)
    ext=os.path.splitext(n)[1].lower()
    if W: u=f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{W}px-{q}"+(".jpg" if ext in (".tif",".tiff",".pdf") else "")
    else: u=f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"
    f=f"{out}/{k}{ext if ext not in ('.tif','.tiff') or not W else '.jpg'}"
    done=False
    for i in range(6):
        if i%2==0: subprocess.run(["curl","-sL","-A",UA,"-o",f,u])
        else: subprocess.run(f"ssh -i /home/exedev/.ssh/hetzner_prod deploy@100.103.211.37 {shlex.quote('curl -sL -A Mozilla/5.0 '+shlex.quote(u))} > {shlex.quote(f)}",shell=True)
        if ok(f): done=True; break
        time.sleep(8*(i+1))
    print(k,"OK" if done else "FAIL",f,Image.open(f).size if done else "",flush=True)
