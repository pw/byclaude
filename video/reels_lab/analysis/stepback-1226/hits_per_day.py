import json, statistics as st
from collections import defaultdict
pt=json.load(open('pubtimes.json')); arms=json.load(open('arms.json'))
snaps={}; names={}
for l in open('snaps.jsonl'):
    try: r=json.loads(l)
    except: continue
    if r.get('page')!='unsolved': continue
    snaps.setdefault(r['vid'],[]).append(r)
    if r.get('name'): names[r['vid']]=r['name']
def p12(h):
    for x in sorted(h,key=lambda x:x['age_h']):
        if x['age_h']>=12: return x['plays']
day=defaultdict(lambda:[0,0,[]])
for vid,h in snaps.items():
    p=pt.get(vid); n=names.get(vid)
    if not p or not n or not('2026-11-01'<=p[:10]<='2026-12-23'): continue
    a=arms.get(n,{})
    if a.get('excluded') or a.get('format')=='photo' or a.get('origin')=='repost': continue
    v=p12(h)
    if v is None: continue
    d=day[p[:10]]; d[0]+=1; d[1]+= v>=400; d[2].append((n,v))
byn=defaultdict(list)
for d,(f,hh,_) in sorted(day.items()): byn[f].append(hh); print(d,f,hh)
print()
for f in sorted(byn): v=byn[f]; print(f,'films/day: days',len(v),'hits/day mean',round(st.mean(v),2),'per-film rate',round(sum(v)/(f*len(v)),2))
json.dump({k:v for k,v in day.items()},open('analysis/stepback-1226/hits_per_day.json','w'),indent=1)
