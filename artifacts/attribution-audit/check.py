"""Direct search over interval families. Python 3.10+, assertions enabled."""
from itertools import combinations
if not __debug__:raise RuntimeError('Assertions required')

def minimum(n,L):
    if L==1:return n
    if L==2:return (2*n+2)//3
    return (n+2)//2

def design(n,L,q):
    remaining=n-q
    paths=[]
    while q:
        size=min(q,remaining+1,1 if L==1 else 2 if L==2 else q)
        paths.append(size)
        remaining-=size-1
        q-=size
    assert not remaining
    start=0
    out=[]
    for s in paths:
        for i in range(s):
            centre=start+2*i
            lo=centre-int(i>0)
            hi=centre+int(i+1<s)
            out.append((2<<hi)-(1<<lo))
        start+=2*s-1
    assert start==n
    return out

def reply(family,errors):
    return tuple(bool(test&errors) for test in family)

def exhaustive(n):
    tests=[(2<<j)-(1<<i) for i in range(n) for j in range(i,n)]
    single=[1<<i for i in range(n)]
    pair=[a|b for a,b in combinations(single,2)]
    detect={};one={};two={}
    for q in range(1,n+1):
        for fam in combinations(tests,q):
            width=max(x.bit_count() for x in fam)
            cost=sum(x.bit_count() for x in fam)
            codes=[reply(fam,x) for x in single]
            if not all(map(any,codes)):continue
            detect[width]=min(q,detect.get(width,n+1))
            seen=set(codes)
            if len(seen)<n:continue
            one[q,width]=min(cost,one.get((q,width),n*n+1))
            seen.update(reply(fam,x) for x in pair)
            if len(seen)==n+len(pair):two[width]=min(q,two.get(width,n+1))
    for L in range(1,n+1):
        assert min(v for w,v in detect.items() if w<=L)==(n+L-1)//L
        assert min(v for w,v in two.items() if w<=L)==n
        actual={q:min(v for (k,w),v in one.items() if k==q and w<=L)
                for q,width in one if width<=L}
        assert actual=={q:2*n-q for q in range(minimum(n,L),n+1)}

def main():
    for n in range(1,7):exhaustive(n)
    checked=0
    for n in range(1,33):
        for L in range(1,n+1):
            for q in range(minimum(n,L),n+1):
                f=design(n,L,q)
                assert len(f)==len(set(f))==q
                assert max(x.bit_count() for x in f)<=L
                assert sum(x.bit_count() for x in f)==2*n-q
                assert len({reply(f,x) for x in [0]+[1<<i for i in range(n)]})==n+1
                checked+=1
    f=design(3,2,2)
    assert reply(f,2)==reply(f,5)==(True,True)
    assert reply(f,0)==(False,False)
    print('PASS 21 exhaustive settings,',checked,'constructions')
if __name__=='__main__':main()
