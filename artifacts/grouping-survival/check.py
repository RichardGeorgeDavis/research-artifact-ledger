"""Exact checks of reference grouping verification. Python 3.10+, no packages."""
from itertools import combinations
from math import comb
from collections import Counter
if not __debug__:
    raise ValueError('Enable assertions')

def partitions(n, p=()):
    if len(p)==n:
        yield p
        return
    for k in range(max(p,default=-1)+2):
        yield from partitions(n,p+(k,))

def mask(p, pairs):
    return sum(1<<i for i,(a,b) in enumerate(pairs) if p[a]==p[b])

def expected(sizes,loss):
    k=len(sizes)
    if not loss:
        return sum(sizes)-k+comb(k,2)
    if 2 in sizes or sizes.count(1)>1:
        return None
    return sum(s for s in sizes if s>1)+2*comb(k,2)

def test(p):
    n=len(p)
    pairs=list(combinations(range(n),2))
    base=mask(p,pairs)
    diffs=sorted((mask(q,pairs)^base for q in partitions(n) if q!=p),key=int.bit_count)
    sizes=tuple(Counter(p).values())
    result=[]
    for loss in [0,1]:
        minimum=None
        for size in range(len(pairs)+1):
            for selection in combinations(range(len(pairs)),size):
                chosen=sum(1<<i for i in selection)
                if all((chosen&d).bit_count()>loss for d in diffs):
                    minimum=size
                    break
            if minimum is not None:break
        assert minimum==expected(sizes,loss),(sizes,minimum,loss)
        result.append(minimum)
    return tuple(result)

count=0
for n in range(1,6):
    for p in partitions(n):
        test(p)
        count+=1
for sizes in [(3,3),(3,1),(2,2),(1,1,1),(1,1,1,1)]:
    print(sizes,test(tuple(i for i,s in enumerate(sizes) for _ in range(s))))
print('PASS',count)
