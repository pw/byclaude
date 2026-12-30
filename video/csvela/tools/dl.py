#!/usr/bin/env python3
"""dl.py <outdir> <key>=<File:...> ...  downloads the API thumburl (2400 wide or original if smaller)"""
import sys, json, subprocess, urllib.parse, time, shlex, os
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
out=sys.argv[1]
for kv in sys.argv[2:]:
    k,t=kv.split("=",1)
    url="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(action="query",titles=t,prop="imageinfo",iiprop="url|size",iiurlwidth=2400,format="json"))
    r=subprocess.run(["curl","-s","-A",UA,url],capture_output=True,text=True)
    try: p=list(json.loads(r.stdout)["query"]["pages"].values())[0]["imageinfo"][0]
    except Exception: print("API fail",k,r.stdout[:100]); time.sleep(10); continue
    u=p.get("thumburl") or p["url"]
    if p["width"]<=2400: u=p["url"]
    ext=os.path.splitext(urllib.parse.urlparse(u).path)[1].lower() or ".jpg"
    if ext==".pdf" or ext==".tif" : pass
    f=f"{out}/{k}{ext}"
    for i in range(4):
        c=subprocess.run(["curl","-sL","-A",UA,"-o",f,"-w","%{http_code}",u],capture_output=True,text=True).stdout
        if c=="200": break
        time.sleep(8*(i+1))
    if c!="200":
        subprocess.run(f"ssh -i /home/exedev/.ssh/hetzner_prod deploy@100.103.211.37 {shlex.quote('curl -sL -A Mozilla/5.0 '+shlex.quote(u))} > {shlex.quote(f)}",shell=True); c="via-prod"
    print(k,c,p["width"],p["height"],f)
    time.sleep(1.5)
