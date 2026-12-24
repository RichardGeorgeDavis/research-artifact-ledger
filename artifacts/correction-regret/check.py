"""Three-state comparison by direct Bayes risk and a separate packing calculation."""
from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
from math import gcd

def vertices():
    # Each possible tie of two action scores is a homogeneous linear equation.
    # Include coordinate planes for simplex boundaries.
    for (a,b,c),(d,e,f) in combinations(product((-1,0,1),repeat=3),2):
        v=(b*f-c*e,c*d-a*f,a*e-b*d)
        if min(v)<0 or max(v)==0:continue
        yield tuple(x//gcd(*v) for x in v)

def accuracy(record,types,mass):
    return sum(max(sum(mass[i] for i in range(3) if record[i]==cell and types[i]&act)
                   for act in (1,2,4)) for cell in set(record))

@lru_cache(None)
def error(family):
    # For <=3 nonempty sets over three actions, solve packing by cases.
    # A common action forces value 1. Three singletons give 3.
    # A disjoint pair gives 2, also an upper bound unless all singletons occur
    # (two actions then meet every set). Otherwise an obstructing triangle has value 3/2.
    if any(all(t&a for t in family) for a in (1,2,4)):return Q(0)
    if {1,2,4}<=family:return Q(2,3)
    if any(not(x&y) for x,y in combinations(family,2)):return Q(1,2)
    if family!=frozenset((3,5,6)):raise ValueError(family)
    return Q(1,3)

def prediction(A,B,types):
    best=Q(0)
    for policy in product((1,2,4),repeat=max(B)+1):
        for cell in set(A):
            family=frozenset(t for a,b,t in zip(A,B,types) if a==cell and t&policy[b])
            if family:best=max(best,error(family))
    return best

def main():
    points=sorted(set(vertices()))
    partitions=[(0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)]
    hist=Counter()
    for types in product(range(1,8),repeat=3):
        scores={a:[accuracy(a,types,m) for m in points] for a in partitions}
        for a,b in product(partitions,repeat=2):
            direct=max(Q(y-x,sum(m)) for x,y,m in zip(scores[a],scores[b],points))
            pred=prediction(a,b,types)
            if direct!=pred:raise ValueError((a,b,types,direct,pred))
            hist[str(pred)]+=1
    print(len(points),'prior vertices;',sum(hist.values()),'cases;',sorted(hist.items()))

if __name__=='__main__':
    main()
