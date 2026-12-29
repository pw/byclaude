#!/usr/bin/env python3
"""Commons licence/size reader: cinfo.py 'File:A.jpg' 'File:B.jpg' ... -> one json line per file (licence from API extmetadata + templates)."""
import json, sys, time, urllib.parse, subprocess
import os
VIA = ['ssh', '-i', os.path.expanduser('~/.ssh/hetzner_prod'), '-o', 'ConnectTimeout=10', 'deploy@100.103.211.37'] if os.environ.get('VIA') == 'prod' else []
import shlex
def wrap(a): return VIA + [' '.join(shlex.quote(x) for x in a)] if VIA else a
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
def get(url):
    for i in range(7):
        r = subprocess.run(wrap(['curl', '-sL', '-A', UA, '-w', '\n%{http_code}', url]), capture_output=True, text=True)
        body, code = r.stdout.rsplit('\n', 1)
        if code == '200': return json.loads(body)
        time.sleep(20 * (i + 1))
    raise SystemExit('HTTP ' + code)
for t in sys.argv[1:]:
    q = urllib.parse.urlencode({'action': 'query', 'titles': t, 'prop': 'imageinfo|templates', 'tllimit': 100,
        'iiprop': 'url|size|extmetadata', 'iiurlwidth': 2400, 'format': 'json'})
    d = get('https://commons.wikimedia.org/w/api.php?' + q)
    p = list(d['query']['pages'].values())[0]
    if 'imageinfo' not in p: print(json.dumps({'title': t, 'missing': True})); continue
    ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
    g = lambda k: m.get(k, {}).get('value', '')
    tpl = [x['title'].replace('Template:', '') for x in p.get('templates', []) if any(s in x['title'] for s in ('PD', 'CC', 'Cc', 'Public', 'GFDL', 'FAL', 'Copyright', 'Fair', 'Non-free'))]
    print(json.dumps({'title': t, 'lic': g('LicenseShortName'), 'licurl': g('LicenseUrl'), 'size': f"{ii['width']}x{ii['height']}",
        'thumb': ii.get('thumburl'), 'orig': ii['url'], 'artist': g('Artist')[:150], 'date': g('DateTimeOriginal')[:60],
        'desc': g('ImageDescription')[:300], 'tpl': tpl[:12]}))
    time.sleep(1)
