import re,json,sys,urllib.request,urllib.parse
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
def search(q,sp=None):
    u="https://www.youtube.com/results?search_query="+urllib.parse.quote(q)+("&sp="+sp if sp else "")
    h=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept-Language":"en-US"})).read().decode()
    d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S).group(1))
    out=[]
    def walk(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o:
                v=o['videoRenderer']
                out.append(("V",v.get('videoId'),''.join(r.get('text','') for r in v.get('title',{}).get('runs',[])),
                    ''.join(r.get('text','') for r in v.get('ownerText',{}).get('runs',[])),
                    v.get('viewCountText',{}).get('simpleText'),v.get('lengthText',{}).get('simpleText'),v.get('publishedTimeText',{}).get('simpleText')))
            if 'shortsLockupViewModel' in o:
                v=o['shortsLockupViewModel']
                vid=v.get('onTap',{}).get('innertubeCommand',{}).get('reelWatchEndpoint',{}).get('videoId')
                out.append(("S",vid,v.get('overlayMetadata',{}).get('primaryText',{}).get('content'),'',v.get('overlayMetadata',{}).get('secondaryText',{}).get('content'),'',''))
            for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d); return out
for q in sys.argv[1:]:
    print("=== ",q)
    for r in search(q): print(" | ".join(str(x) for x in r))
