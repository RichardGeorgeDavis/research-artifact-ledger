"""Python 3.10+, standard library, run with assertions."""
from itertools import combinations
from functools import lru_cache
if not __debug__:raise ValueError('Assertions required')

def run(m,n):
    size=2*(m+n)
    paths=[]
    critical=set()
    def overlap(p):
        return any(max(p.index(a),p.index(b))<min(p.index(a+1),p.index(b+1))
                   for a in range(0,2*m,2) for b in range(2*m,size,2))
    for slots in combinations(range(size),2*m):
        a,b=iter(range(2*m)),iter(range(2*m,size))
        p=tuple(next(a if i in slots else b) for i in range(size))
        label=overlap(p)
        paths.append((p,label))
        if not label:
            for i in range(size-1):
                x,y=p[i:i+2]
                if (x<2*m)==(y<2*m):continue
                q=p[:i]+(y,x)+p[i+2:]
                if overlap(q):critical.add(tuple(sorted((x,y))))
    pairs=[(a,b) for a in range(2*m) for b in range(2*m,size)]
    assert critical=={(a,b) for a,b in pairs if (a+b)%2}
    assert len(critical)==2*m*n
    masks=[sum(1<<i for i,(p,_) in enumerate(paths) if p.index(a)<p.index(b)) for a,b in pairs]
    labels=sum(1<<i for i,(_,v) in enumerate(paths) if v)
    universe=(1<<len(paths))-1
    signatures={}
    for p,v in paths:
        key=tuple(p.index(a)<p.index(b) for a,b in sorted(critical))
        assert signatures.setdefault(key,v)==v
    @lru_cache(None)
    def possible(s,k):
        if not s&labels or not s&~labels:return True
        if not k:return False
        return any(possible(t,k-1) and possible(s^t,k-1) for mask in masks
                   if (t:=s&mask) and t!=s)
    depth=next(k for k in range(2*(m+n-1)+1) if possible(universe,k))
    print(m,n,len(paths),len(critical),depth)
for m,n in [(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]:run(m,n)
# The calculation above permits adaptive access to all pair comparisons.
# A terminal query can be cheaper than an advance choice of sensors.
