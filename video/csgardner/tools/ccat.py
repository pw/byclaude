#!/usr/bin/env python3
import json, sys, time, urllib.parse, subprocess
import os
VIA = ['ssh', '-i', os.path.expanduser('~/.ssh/hetzner_prod'), '-o', 'ConnectTimeout=10', 'deploy@100.103.211.37'] if os.environ.get('VIA') == 'prod' else []
import shlex
def wrap(a): return VIA + [' '.join(shlex.quote(x) for x in a)] if VIA else a
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
for c in sys.argv[1:]:
    q = urllib.parse.urlencode({'action': 'query', 'list': 'categorymembers', 'cmtitle': 'Category:' + c, 'cmlimit': 200, 'format': 'json'})
    for i in range(5):
        r = subprocess.run(wrap(['curl', '-sL', '-A', UA, 'https://commons.wikimedia.org/w/api.php?' + q]), capture_output=True, text=True)
        try: d = json.loads(r.stdout); break
        except Exception: time.sleep(8 * (i + 1))
    print('==', c); [print(m['title']) for m in d['query']['categorymembers']]; time.sleep(2)
