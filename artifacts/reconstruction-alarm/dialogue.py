"""Python 3.10+. Deterministic finite alarm and prefix checks. No dependencies."""
from collections import defaultdict
from itertools import permutations, product
if not __debug__:
    raise RuntimeError("Run without optimisation")
def alarm(q):
    return int(any(abs(i-v)>1 for i,v in enumerate(q,1)))
def swap(q):
    return tuple({1:3,3:1}.get(v,v) for v in q)
def inspect(n):
    groups=defaultdict(lambda:defaultdict(set))
    examples=set()
    for q in permutations(range(1,n+1)):
        z=(tuple(i%2 for i in q),alarm(q))
        i,j=q.index(1)+1,q.index(3)+1
        other=int(any(abs(h-v)>1 for h,v in enumerate(q,1) if v not in (1,3)))
        b=int(other or abs(i-3)>1 or abs(j-1)>1)
        assert b==alarm(swap(q))
        for f in (0,1):
            p=swap(q) if f else q
            t=alarm(p)
            assert t==(b if f else z[1])
            examples.add((z[1],t,f))
            for name,v in [('flag',(z,f)),('pair',(z,f,i,j)),('extra',(z,f,i,j,other)),('full',(z,f,q)),('export',z)]:
                groups[name][v].add((p,t))
    for name,d in groups.items():
        mixed=[v for v,s in d.items() if len({t for p,t in s})==2]
        print(n,name,len(d),len(mixed),sum(len(s)>1 for s in d.values()),max(map(len,d.values())))
        if name=='pair':assert len(mixed)>0
        if name in ('extra','full'):assert not mixed
    # Swap confirmed. Jobs 2 and 4 alone change the truth.
    suffix=tuple(range(5,n+1))
    p=(1,2,3,4)+suffix
    r=(1,4,3,2)+suffix
    assert alarm(p)!=alarm(r) and alarm(swap(p))==alarm(swap(r))==1
    assert [(h,swap(p).index(h)) for h in (1,3)]==[(h,swap(r).index(h)) for h in (1,3)]
    assert {q%2 for q in p}=={0,1} and tuple(x%2 for x in swap(p))==tuple(x%2 for x in swap(r))
    assert examples=={(0,0,0),(1,1,0),(0,1,1),(1,0,1),(1,1,1)}
    rows=((1,1,0),(0,1,1))
    assert len(set(zip(*rows)))==3
    print('teaching rows',rows,'codes',list(zip(*rows)))
    for errors,answer in [(0,2),(1,5)]:
        for length in range(1,6):
            if any(min(sum(row[i]!=row[j] for row in trial) for i,j in [(0,1),(1,2),(0,2)])>=2*errors+1 for trial in product(sorted(examples),repeat=length)):
                break
        assert length==answer
def book(k,m):
    # Encode the whole pair (lesson, mask) as a prefix, not a substring of mask.
    limit=(m*3**k-1).bit_length()
    entries=sorted((limit-sum(x),lesson,x) for lesson in range(m) for x in product((0,1),repeat=k))
    pos=0
    dec={}
    for length,lesson,x in entries:
        block=1<<sum(x)
        assert pos%block==0
        code=format(pos//block,'0%db'%length)
        assert len(code)==length and all(code[:h] not in dec for h in range(1,length+1))
        dec[code]=(lesson,x)
        pos+=block
    assert pos==m*3**k<=2**limit
    return limit,dec
def receive(bits,dec):
    for j in range(1,len(bits)+1):
        if bits[:j] in dec:
            m,x=dec[bits[:j]]
            assert len(bits)-j==sum(x)
            it=iter(map(int,bits[j:]))
            return m,x,tuple(next(it) if v else 0 for v in x)
    raise ValueError("unknown prefix")
def trial(k,m):
    limit,d=book(k,m)
    seen=set()
    for code,(lesson,x) in d.items():
        for y in product((0,1),repeat=k):
            bits=code+''.join(str(v) for v,a in zip(y,x) if a)
            assert len(bits)==limit
            assert receive(bits,d)==(lesson,x,tuple(a*b for a,b in zip(x,y)))
            seen.add(bits)
    assert len(seen)==m*3**k
    return limit
if __name__=='__main__':
    for n in (4,6):inspect(n)
    print('k agreed separate integrated simultaneous-agreed')
    for k in range(1,9):
        a=trial(k,1)
        print(k,a,2+a,trial(k,3),2*k)
