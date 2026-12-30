import json,sys,subprocess,urllib.parse
# fetchfile.py "File:X" out  -> downloads thumburl (2400) or original
t,out=sys.argv[1],sys.argv[2]
q="action=query&prop=imageinfo&iiprop=url|size&iiurlwidth=2400&titles="+urllib.parse.quote(t)
d=json.loads(subprocess.run(["./capi.sh",q],capture_output=True,text=True).stdout)
ii=list(d['query']['pages'].values())[0]['imageinfo'][0]
u=ii.get('thumburl') or ii['url']
if ii['width']<=2400: u=ii['url']
u=u.split('?')[0]
print(t,ii['width'],ii['height'],u)
subprocess.run(["./get.sh",u,out])
