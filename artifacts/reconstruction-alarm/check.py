"""Python 3.10+, standard library. Compare all visible words, not sampled orders."""
from itertools import permutations, combinations
if not __debug__: raise RuntimeError('enable assertions')

def partitions(n,p=()):
    if len(p)==n:
        yield p
    else:
        for x in range(max(p,default=-1)+2):
            yield from partitions(n,p+(x,))

def distance(p):
    return max(abs(i-x) for i,x in enumerate(p))

def observe(p,labels):
    return bytes(labels[i] for i in p)

def test(n):
    cases=0
    levels=[[] for _ in range(n)]
    for p in permutations(range(n)):
        levels[distance(p)].append(p)
    labels_list=list(partitions(n))
    for d in range(1,n-1):
        good=sum(levels[:d+1],[])
        for D in range(d+1,n):
            bad=sum(levels[d+1:D+1],[])
            both=detect=n
            for labels in labels_list:
                words={observe(p,labels) for p in good}
                separates=all(observe(p,labels) not in words for p in bad)
                recovers=separates and len(words)==len(good)
                close=[(i,j) for i,j in combinations(range(n),2)
                       if labels[i]==labels[j] and j-i<=d+D]
                assert recovers==(not close)
                assert separates==all(n-1-d<=i<j<=d for i,j in close)
                size=len(set(labels))
                if separates:detect=min(detect,size)
                if recovers:both=min(both,size)
                cases+=1
            assert both==min(n,d+D+1)
            assert detect==min(both,2*(n-1-d)+1)
            if n==6:
                plan=[i%(2*d) for i in range(n)]
                seen={observe(p,plan) for p in good}
                hidden=sum(observe(p,plan) in seen for p in bad)
                print(d,D,len(good),len(bad),hidden,detect,both)
    return cases

if __name__=='__main__':
    print('partition tests',sum(test(n) for n in range(3,8)))
