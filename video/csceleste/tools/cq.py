#!/usr/bin/env python3
"""Commons helper: search <terms> | info <File:...>  (licence from the API)"""
import shlex, sys, json, urllib.parse, subprocess, time
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
API="https://commons.wikimedia.org/w/api.php?"
def get(params):
    url=API+urllib.parse.urlencode(params)
    for i in range(3):
        r=subprocess.run(["ssh","-i","/home/exedev/.ssh/hetzner_prod","deploy@100.103.211.37","curl -sL -A Mozilla/5.0 "+shlex.quote(url)],capture_output=True,text=True)
        try: return json.loads(r.stdout)
        except Exception: print("prod fail",r.stdout[:80],file=sys.stderr); time.sleep(6*(i+1))
    for i in range(5):
        r=subprocess.run(["curl","-s","-A",UA,"-w","\n%{http_code}",url],capture_output=True,text=True)
        body,code=r.stdout.rsplit("\n",1)
        if code=="200": return json.loads(body)
        print("HTTP",code,file=sys.stderr); time.sleep(5*(i+1))
    r=subprocess.run(["ssh","-i","/home/exedev/.ssh/hetzner_prod","deploy@100.103.211.37","curl -sL -A Mozilla/5.0 "+shlex.quote(url)],capture_output=True,text=True)
    return json.loads(r.stdout)
if sys.argv[1]=="search":
    d=get(dict(action="query",list="search",srsearch=" ".join(sys.argv[2:]),srnamespace=6,srlimit=40,format="json"))
    for x in d["query"]["search"]: print(x["title"])
else:
    ts=sys.argv[2:]
    for i in range(0,len(ts),20):
        d=get(dict(action="query",titles="|".join(ts[i:i+20]),prop="imageinfo",iiprop="url|size|extmetadata",iiurlwidth=2400,format="json"))
        for p in d["query"]["pages"].values():
            if "imageinfo" not in p: print("MISSING",p.get("title")); continue
            ii=p["imageinfo"][0]; m=ii.get("extmetadata",{})
            g=lambda k:(m.get(k,{}).get("value","") or "")[:200]
            print(json.dumps(dict(t=p["title"],size=f'{ii["width"]}x{ii["height"]}',lic=g("LicenseShortName"),usage=g("UsageTerms"),cat=g("Categories")[:300],artist=g("Artist")[:150],date=g("DateTimeOriginal"),desc=g("ImageDescription")[:300],thumb=ii.get("thumburl"),url=ii["url"]),ensure_ascii=False))
