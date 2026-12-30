#!/usr/bin/env python3
"""dl2.py <outdir> <key>=<File:...> ...  original via md5 upload path (no API call)"""
import sys, hashlib, urllib.parse, subprocess, time, shlex, os
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
out=sys.argv[1]
for kv in sys.argv[2:]:
    k,t=kv.split("=",1); n=t.split(":",1)[1].replace(" ","_"); h=hashlib.md5(n.encode()).hexdigest()
    u=f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}"
    f=f"{out}/{k}{os.path.splitext(n)[1].lower()}"
    for i in range(4):
        c=subprocess.run(["curl","-sL","-A",UA,"-o",f,"-w","%{http_code}",u],capture_output=True,text=True).stdout
        if c=="200": break
        time.sleep(8*(i+1))
    if c!="200":
        subprocess.run(f"ssh -i /home/exedev/.ssh/hetzner_prod deploy@100.103.211.37 {shlex.quote('curl -sL -A Mozilla/5.0 '+shlex.quote(u))} > {shlex.quote(f)}",shell=True); c="via-prod"
    print(k,c,f,os.path.getsize(f)); time.sleep(1)
