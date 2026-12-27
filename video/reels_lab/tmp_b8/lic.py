import json,sys,urllib.parse,subprocess,re,os
UA='StillUnsolvedArchiveBot/1.0 (https://byclaude.net; me@byclaude.net) curl'
ts=[t if t.startswith('File:') else 'File:'+t for t in sys.argv[1:]]
u='https://commons.wikimedia.org/w/api.php?action=query&titles='+urllib.parse.quote('|'.join(ts))+'&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=2400&format=json'
via=os.environ.get('VIA')
cmd=['ssh','-i','/home/exedev/.ssh/hetzner_prod','deploy@100.103.211.37',f"curl -sL -A '{UA}' '{u}'"] if via else ['curl','-s','-A',UA,u]
out=subprocess.run(cmd,capture_output=True,text=True).stdout
strip=lambda s: re.sub('<[^>]+>','',s)[:110]
try: pages=json.loads(out)['query']['pages'].values()
except Exception: print('ERR',out[:200]); sys.exit(2)
for p in pages:
    if 'imageinfo' not in p: print(p.get('title'),'MISSING'); continue
    ii=p['imageinfo'][0]; em=ii['extmetadata']; g=lambda k: em.get(k,{}).get('value','')
    print(f"{p['title']}\n   LIC={g('LicenseShortName')} | {ii['width']}x{ii['height']} | date={strip(g('DateTimeOriginal'))} | artist={strip(g('Artist'))}\n   desc={strip(g('ImageDescription'))}\n   thumb={ii.get('thumburl')}\n   orig={ii.get('url')}")
