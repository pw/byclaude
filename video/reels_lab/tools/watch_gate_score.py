import json
d=json.load(open('analysis/watch-gate-1h-data-1212.json'))
excl={'pdleichhardt'}
el=[]
for r in d:
    n=r[0]
    if len(r)<8 or r[2] is None or n in excl: continue
    _,post,age,p1,w1,ln,p12,pnow=r
    if ln is None or ln<=30 or p12 is None: continue
    if p1>=260: print('INELIGIBLE (expanded by 1h):',n,p1,w1,p12); continue
    el.append((n,p1,w1,p12,p12>=400))
print('eligible',len(el),'hits',sum(e[4] for e in el))
def auc(xs):
    pos=[w for _,_,w,_,h in xs if h]; neg=[w for _,_,w,_,h in xs if not h]
    s=0
    for a in pos:
        for b in neg: s+= 1 if a>b else 0.5 if a==b else 0
    return s/(len(pos)*len(neg)) if pos and neg else None
print('AUC',auc(el))
tp=sum(1 for e in el if e[2]>=7.3 and e[4]); fp=sum(1 for e in el if e[2]>=7.3 and not e[4]); fn=sum(1 for e in el if e[2]<7.3 and e[4]); tn=sum(1 for e in el if e[2]<7.3 and not e[4])
print('rule acc',(tp+tn)/len(el),'always-floor acc',1-sum(e[4] for e in el)/len(el),'tp fp fn tn',tp,fp,fn,tn)
for e in sorted(el,key=lambda e:-e[2]): print(e)
el2=[e for e in el if e[1]>=20]
print('\nsensitivity >=20 plays at 1h: n',len(el2),'hits',sum(e[4] for e in el2),'AUC',auc(el2))
import random
random.seed(1)
ws=[e[2] for e in el]; obs=auc(el); k=0;N=20000
for _ in range(N):
    hs=set(random.sample(range(len(el)),3))
    xs=[(None,None,ws[i],None,i in hs) for i in range(len(el))]
    if auc(xs)>=obs: k+=1
print('perm p(AUC>=obs)',k/N)
