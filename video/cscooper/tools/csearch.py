#!/usr/bin/env python3
import json, sys, time, urllib.parse, subprocess
import os
VIA = ['ssh', '-i', os.path.expanduser('~/.ssh/hetzner_prod'), '-o', 'ConnectTimeout=10', 'deploy@100.103.211.37'] if os.environ.get('VIA') == 'prod' else []
import shlex
def wrap(a): return VIA + [' '.join(shlex.quote(x) for x in a)] if VIA else a
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
for s in sys.argv[1:]:
    q = urllib.parse.urlencode({'action': 'query', 'list': 'search', 'srsearch': s, 'srnamespace': 6, 'srlimit': 40, 'format': 'json'})
    for i in range(6):
        r = subprocess.run(wrap(['curl', '-sL', '-A', UA, 'https://commons.wikimedia.org/w/api.php?' + q]), capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            if 'query' in d: break
            time.sleep(20 * (i + 1))
        except Exception: time.sleep(20 * (i + 1))
    print('==', s); [print(m['title']) for m in d['query']['search']]; time.sleep(3)
