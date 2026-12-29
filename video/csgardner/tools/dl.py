#!/usr/bin/env python3
"""dl.py <jsonl> <outdir> [title substrings...]: fetch each file at original pixels (orig URL if width<=3840, else the
standard 3840px thumb), from exe.dev directly; falls back to the 1920px standard thumb. Name = sanitized title."""
import json, sys, os, re, subprocess, time, urllib.parse
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
def fetch(url, p):
    r = subprocess.run(['curl', '-s', '-A', UA, '-o', p, '-w', '%{http_code}', url], capture_output=True, text=True)
    return r.stdout == '200' and os.path.getsize(p) > 5000
for l in open(sys.argv[1]):
    try: d = json.loads(l)
    except Exception: continue
    if d.get('missing'): continue
    if len(sys.argv) > 3 and not any(k in d['title'] for k in sys.argv[3:]): continue
    orig = d['orig'].split('?')[0]; w = int(d['size'].split('x')[0])
    m = re.match(r'(https://upload.wikimedia.org/wikipedia/commons)/(\w)/(\w\w)/(.+)$', orig)
    base, fn = m.group(1), m.group(4)
    thumb = lambda tw: f"{base}/thumb/{m.group(2)}/{m.group(3)}/{fn}/{tw}px-{fn}" + ('.jpg' if fn.lower().endswith(('.tif', '.tiff')) else '')
    ext = os.path.splitext(fn)[1].lower()
    name = re.sub(r'[^A-Za-z0-9]+', '_', d['title'][5:])[:48] + "_" + __import__("hashlib").md5(d["title"].encode()).hexdigest()[:6] + ('.jpg' if ext in ('.tif', '.tiff') else ext)
    p = os.path.join(out, name)
    if os.path.exists(p) and os.path.getsize(p) > 5000 and open(p, 'rb').read(2) != b'<!': print('have', name); continue
    tries = ([orig] if w <= 3840 else [thumb(3840)]) + [thumb(1920)] if w > 1920 else [orig]
    ok = False
    for i in range(4):
        for u in tries:
            if fetch(u, p): ok = True; break
            time.sleep(3)
        if ok: break
        time.sleep(20 * (i + 1))
    print(name, os.path.getsize(p), 'OK' if ok else 'FAIL', flush=True); time.sleep(2)
