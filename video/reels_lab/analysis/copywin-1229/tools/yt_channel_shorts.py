import re,json,sys
h=open(sys.argv[1]).read()
m=re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S)
d=json.loads(m.group(1))
out=[]
def walk(o):
    if isinstance(o,dict):
        if 'shortsLockupViewModel' in o:
            v=o['shortsLockupViewModel']
            vid=v.get('onTap',{}).get('innertubeCommand',{}).get('reelWatchEndpoint',{}).get('videoId')
            t=v.get('overlayMetadata',{}).get('primaryText',{}).get('content')
            vw=v.get('overlayMetadata',{}).get('secondaryText',{}).get('content')
            out.append((vid,t,vw))
        for x in o.values(): walk(x)
    elif isinstance(o,list):
        for x in o: walk(x)
walk(d)
for r in out: print(*r,sep=' | ')
