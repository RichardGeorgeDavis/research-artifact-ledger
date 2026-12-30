"""Exhaust the finite identity-binding model. Python 3.10+."""
from collections import defaultdict
from itertools import permutations
if not __debug__:
    raise RuntimeError('Enable assertions')

def fails(order):
    return any(abs(j-i)>1 for i,j in enumerate(order,1))

def exchange(order):
    return tuple({1:3,3:1}.get(j,j) for j in order)

for n,expected in [(4,(11,10,5,4)),(6,(33,26,13,36))]:
    groups=defaultdict(set)
    full=defaultdict(set)
    for report in permutations(range(1,n+1)):
        key=(tuple(j%2 for j in report),fails(report))
        for flag,truth in enumerate((report,exchange(report))):
            groups[key].add((fails(truth),flag,truth))
            full[report].add(fails(truth))
    mixed=sum(len({a for a,f,p in vs})>1 for vs in groups.values())
    known=sum(len({a for a,f,p in vs if f})>1 for vs in groups.values())
    orders=max(len({p for a,f,p in vs}) for vs in groups.values())
    assert all(len({p for a,f,p in vs})>1 for vs in groups.values())
    assert max(len({(a,f) for a,f,p in vs}) for vs in groups.values())==3
    assert sum(len(v)>1 for v in full.values())==mixed
    assert (len(groups),mixed,known,orders)==expected
    print(n,len(groups),mixed,known,orders)
