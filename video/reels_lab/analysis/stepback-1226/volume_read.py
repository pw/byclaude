import json, statistics as st, math, datetime as dt
pt=json.load(open('pubtimes.json'))
arms=json.load(open('arms.json'))
s4=json.load(open('slot4.json')); s4film=dict(zip(s4['days'],s4['films']))
FOUR=set(json.load(open('analysis/volume-1210.json'))['four_slot_days'])
snaps={}
names={}
for l in open('snaps.jsonl'):
    try: r=json.loads(l)
    except: continue
    if r.get('page')!='unsolved': continue
    snaps.setdefault(r['vid'],[]).append(r)
    if r.get('name'): names[r['vid']]=r['name']
def first_at(h,age):
    for x in sorted(h,key=lambda x:x['age_h']):
        if x['age_h']>=age: return x['plays']
    return None
def armsof(n):
    a=arms.get(n) if isinstance(arms,dict) else None
    return a or {}
rows=[]
for vid,h in snaps.items():
    p=pt.get(vid); n=names.get(vid)
    if not p or not n: continue
    d=p[:10]
    if not ('2026-12-10'<=d<='2026-12-23'): continue
    a=armsof(n)
    rows.append(dict(day=d,time=p[11:16],name=n,concept=a.get('concept','house'),excluded=bool(a.get('excluded')),
        p12=first_at(h,12),p24=first_at(h,24),p72=first_at(h,72),now=h[-1]['plays'],
        slot4=(s4film.get(d)==n)))
json.dump(rows,open('analysis/stepback-1226/volume_rows.json','w'),indent=1)
reg={True:[],False:[]}; extra=[]
for r in rows:
    if r['concept']!='house' or r['excluded']: continue
    if r['slot4']: extra.append(r); continue
    reg[r['day'] in FOUR].append(r)
for k in (True,False):
    v=[r['p24'] for r in reg[k] if r['p24'] is not None]
    hits=sum(1 for r in reg[k] if (r['p12'] or 0)>=400)
    print('4-slot days' if k else '3-slot days', 'regular films n=',len(v),'median p24',st.median(v),'geo mean',round(math.exp(st.mean(math.log(x) for x in v))),'hits>=400@12h',hits,'big>=1000 now',sum(1 for r in reg[k] if r['now']>=1000))
print('slot4 extras', [(r['day'],r['name'],r['p24'],r['now']) for r in extra])
from collections import Counter
print(Counter(r['day'] for r in rows))
for r in sorted(rows,key=lambda r:(r['day'],r['time'])): print(r['day'],r['time'],r['name'],r['concept'],r['p12'],r['p24'],r['now'],'S4' if r['slot4'] else '', '4day' if r['day'] in FOUR else '')
