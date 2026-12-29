"""Check dispatch labels directly against all surviving identity sequences."""
from itertools import permutations
from collections import Counter
if not __debug__: raise RuntimeError('enable assertions')

def partitions(n,prefix=()):
    if len(prefix)==n:
        yield prefix
    else:
        for x in range(max(prefix,default=-1)+2):
            yield from partitions(n,prefix+(x,))

def schedules(n,d):
    return [p for p in permutations(range(n)) if all(abs(i-x)<=d for i,x in enumerate(p))]

def identifies(labels,worlds):
    seen=set()
    for p in worlds:
        t=tuple(labels[x] for x in p)
        if t in seen:return False
        seen.add(t)
    return True

def spacing(labels,bound):
    return all(x!=labels[j] for i,x in enumerate(labels)
               for j in range(i+1,min(len(labels),i+bound)))

def main():
    checked=0
    for n in range(1,8):
        for d in range(1,min(n,3)+1):
            full=schedules(n,d)
            short=sorted({p[:i]+p[i+1:] for p in full for i in range(n)})
            minima=[]
            for worlds,bound in ((full,2*d),(short,2*d+2)):
                best=n
                for labels in partitions(n):
                    ok=identifies(labels,worlds)
                    assert ok==spacing(labels,bound),(n,d,labels)
                    if ok:best=min(best,len(set(labels)))
                    checked+=1
                assert best==min(n,bound)
                minima.append(best)
            if n==6:
                for i in range(n):
                    c=Counter(tuple(x%(2*d) for j,x in enumerate(p) if j!=i) for p in full)
                    assert max(c.values())==1
                print(n,d,len(full),len(short),*minima)
    print('partition tests',checked)
if __name__=='__main__':main()
