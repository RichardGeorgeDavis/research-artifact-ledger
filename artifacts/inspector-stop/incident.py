"""Enumerate added incidents and process-log exposure. No dependencies."""
from itertools import combinations, product
from functools import cache
from collections import Counter
if not __debug__: raise RuntimeError('enable assertions')
names='AEPQR'
old={'':'','AB':'AQ','BC':'','CD':'R','DE':'E','EA':'AEP'}
def subsets(s):
    for n in range(len(s)+1):
        for q in combinations(s,n):yield ''.join(q)

def game(group,log=None):
    failure={**old,'X':group}
    states=tuple((b,f) for b in range(2) for f in failure if b or f!='EA')
    def allowed(w,k):
        b,f=w
        if k=='L':return (0,1) if f in log else (int(f=='X'),)
        return (0,1) if k in failure[f] else (b,)
    menu=names+('L' if log is not None else '')
    def exact(q,safe=False):
        return all(any(set(allowed(u,k)).isdisjoint(allowed(v,k)) for k in q)
                   for u,v in product(states,repeat=2) if u[0]<v[0] and
                   (not safe or not u[1] or not v[1]))
    @cache
    def depth(W):
        if len({b for b,f in W})<=1:return 0
        best=99
        for k in menu:
            branches=[tuple(w for w in W if x in allowed(w,k)) for x in (0,1)]
            if W not in branches:best=min(best,1+max(map(depth,branches)))
        return best
    return exact,lambda:depth(states)
bad=[];counts=Counter()
for s in list(subsets(names))[1:]:
    check,_=game(s)
    mode='exact' if check(names) else 'refuse' if check(names,True) else 'neither'
    counts[mode]+=1
    if mode!='exact':bad.append(s)
    assert game(s,())[0](names+'L')==(s!=names)
    assert game(s,('X',))[0](names+'L')==check(names)
print(dict(counts))
print('minimal',[s for s in bad if not any(set(t)<set(s) for t in bad)])
for fault in ((),('X',),('EA',),('AB','BC','CD','DE')):
    check,depth=game('EQR',fault)
    plans=[q for q in subsets(names+'L') if check(q)]
    print('log exposed',fault,'fixed',[q for q in plans if len(q)==len(plans[0])],'adaptive',depth() if plans else None)
