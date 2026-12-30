import json,sys,subprocess,urllib.parse,re
titles=sys.argv[1:]
q="action=query&prop=imageinfo|templates&tllimit=500&iiprop=url|size|extmetadata&iiurlwidth=2400&titles="+urllib.parse.quote("|".join(titles))
out=subprocess.run(["./capi.sh",q],capture_output=True,text=True).stdout
d=json.loads(out)
for p in d['query']['pages'].values():
    ii=p.get('imageinfo',[{}])[0]; em=ii.get('extmetadata',{})
    g=lambda k: re.sub('<[^>]+>','',em.get(k,{}).get('value',''))[:300]
    print('==',p['title'], ii.get('width'),'x',ii.get('height'))
    print(' LIC:',g('LicenseShortName'),'|',g('License'),'| UsageTerms',g('UsageTerms'))
    print(' tmpl:',[t['title'] for t in p.get('templates',[]) if re.search('PD|CC|cc|Public|License|licen',t['title'])][:12])
    print(' artist:',g('Artist'),'| date:',g('DateTimeOriginal'))
    print(' desc:',g('ImageDescription'))
    print(' thumb:',ii.get('thumburl')); print(' url:',ii.get('url'))
