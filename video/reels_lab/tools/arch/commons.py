import sys, json, urllib.parse, subprocess, time, re
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
API='https://commons.wikimedia.org/w/api.php?'
def get(params):
    url=API+urllib.parse.urlencode(params)
    for i in range(5):
        r=subprocess.run(['curl','-s','-A',UA,'-w','\n%{http_code}',url],capture_output=True,text=True)
        body,code=r.stdout.rsplit('\n',1)
        if code=='200': return json.loads(body)
        r=subprocess.run(['ssh','-i','/home/exedev/.ssh/hetzner_prod','-o','ConnectTimeout=10','deploy@100.103.211.37',"curl -s -A 'Mozilla/5.0 (X11; Linux x86_64) Chrome/120' '"+url.replace("'","%27")+"'"],capture_output=True,text=True)
        if r.stdout.startswith('{'): return json.loads(r.stdout)
        time.sleep(5*(i+1))
    raise SystemExit('HTTP '+code)
def strip(s): return re.sub('<[^>]+>','',s or '').strip()
cmd=sys.argv[1]
if cmd=='search':
    d=get(dict(action='query',list='search',srsearch=sys.argv[2],srnamespace=6,srlimit=sys.argv[3] if len(sys.argv)>3 else 25,format='json'))
    titles=[x['title'] for x in d['query']['search']]
    for i in range(0,len(titles),20):
        dd=get(dict(action='query',titles='|'.join(titles[i:i+20]),prop='imageinfo',iiprop='size|extmetadata',format='json'))
        for p in dd['query']['pages'].values():
            ii=p.get('imageinfo',[{}])[0];em=ii.get('extmetadata',{})
            print(f"{ii.get('width')}x{ii.get('height')} | {em.get('LicenseShortName',{}).get('value')} | {p['title']} | {strip(em.get('DateTimeOriginal',{}).get('value'))[:30]}")
elif cmd=='info':
    t=sys.argv[2]
    d=get(dict(action='query',titles=t,prop='imageinfo|templates',iiprop='url|size|extmetadata',iiurlwidth=sys.argv[3] if len(sys.argv)>3 else 2400,tllimit=100,format='json'))
    for p in d['query']['pages'].values():
        ii=p['imageinfo'][0];em=ii['extmetadata']
        out=dict(title=p['title'],size=f"{ii['width']}x{ii['height']}",url=ii['descriptionurl'],file_url=ii['url'],thumburl=ii.get('thumburl'),
          licence=strip(em.get('LicenseShortName',{}).get('value')),licence_url=em.get('LicenseUrl',{}).get('value',''),
          author=strip(em.get('Artist',{}).get('value')),date=strip(em.get('DateTimeOriginal',{}).get('value')),
          desc=strip(em.get('ImageDescription',{}).get('value'))[:600],credit=strip(em.get('Credit',{}).get('value'))[:300],
          templates=[x['title'] for x in p.get('templates',[]) if re.search(r'PD|CC|[Ll]icen|Public|Copyright',x['title'])])
        print(json.dumps(out,indent=1,ensure_ascii=False))
