"""Exhaust all non-empty families of subsets of four ordered slots."""
from math import comb
from functools import reduce
from operator import or_
if not __debug__: raise RuntimeError('Assertions required')
def minimal(f):
    return frozenset(x for x in f if not any(y!=x and x&y==y for y in f))
def answer(f,q):
    hits=[bool(x&q) for x in f]
    return any(hits),all(hits)
def summary(f):
    return reduce(or_,f),minimal(f)
def reply(record,q):
    u,m=record
    return bool(u&q),all(x&q for x in m)
def intervals(n):
    return [(2**j-2**i) for i in range(n) for j in range(i+1,n+1)]
def trial(n):
    sets=range(2**n)
    forward={};reverse={};wins={};reverse_wins={}
    for bits in range(1,2**len(sets)):
        f=[s for s in sets if bits>>s&1]
        k=summary(f)
        a=tuple(answer(f,q) for q in sets)
        assert a==tuple(reply(k,q) for q in sets)
        assert forward.setdefault(k,a)==a and reverse.setdefault(a,k)==k
        # Keep maximal contiguous windows that miss some history.
        fail=[q for q in intervals(n) if not a[q][1]]
        w=k[0],frozenset(x for x in fail if not any(x!=y and x&y==x for y in fail))
        b=tuple(a[q] for q in intervals(n))
        assert wins.setdefault(w,b)==b and reverse_wins.setdefault(b,w)==w
        assert b==tuple((bool(w[0]&q),not any(q&x==q for x in w[1])) for q in intervals(n))
    print(n,bits,len(forward),len(wins))
for n in range(1,5):trial(n)
for n in range(1,13):
    for r in range((n+1)//2+1):
        assert sum((x&~(x<<1)).bit_count()==r for x in range(2**n))==comb(n+1,2*r)
# Equal union, intersection and window answers, different disconnected query.
f=[1,3,4];g=[1,2,4]
assert all(answer(f,q)==answer(g,q) for q in intervals(3))
assert answer(f,5)==(True,True) and answer(g,5)==(True,False)
# A relabelling of histories defeats a later history-specific filter.
assert summary([1,2])==summary([2,1])
assert answer([1],1)!=answer([2],1)
print('PASS')
