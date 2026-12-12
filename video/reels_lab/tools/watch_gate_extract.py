import json,collections
from datetime import datetime,timezone
reg=datetime(2026,11,28,5,20,tzinfo=timezone.utc)
rows=collections.defaultdict(list)
for l in open('snaps.jsonl'):
    try:d=json.loads(l)
    except:continue
    if d.get('page')!='unsolved' or d.get('kind')=='photo':continue
    rows[d['name']].append(d)
out=[]
for n,rs in rows.items():
    rs.sort(key=lambda d:d['t'])
    t0=datetime.fromisoformat(rs[0]['t'])
    from datetime import timedelta
    post=t0-timedelta(hours=rs[0]['age_h'])
    if post<reg: continue
    early=[d for d in rs if 0.4<=d['age_h']<=2.0]
    if not early: out.append((n,post,None,None,None,None,'no1h'));continue
    e=min(early,key=lambda d:abs(d['age_h']-1))
    late=[d for d in rs if d['age_h']>=12]
    lp=late[0]['plays'] if late else None
    out.append((n,post,e['age_h'],e['plays'],e['watch_s'],e.get('len_s'),lp,rs[-1]['plays']))
out.sort(key=lambda x:x[1])
for o in out: print(o[0],o[1].strftime('%m-%d %H:%M'),*o[2:])
json.dump([[o[0],o[1].isoformat()]+list(o[2:]) for o in out],open('analysis/watch-gate-1h-data-1212.json','w'))
