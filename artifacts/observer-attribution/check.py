"""Enumerate labelled binary reports independently of the window-count decoder."""
from collections import defaultdict
from itertools import product, combinations
from math import comb
if not __debug__: raise ValueError("Run with assertions enabled")

def table(history,L):
    out={}
    for i in range(len(history)):
        seen=0
        for j in range(i,min(i+L,len(history))):
            seen |= history[j]
            out[i,j]=seen.bit_count()
    return out

def codec(m,n,L,T,history=None,rank=0):
    """Encode if history is provided, otherwise decode a mixed-radix index."""
    last=[-1]*m
    size=1
    result=[]
    for t in range(n):
        left=max(0,t-L+1)
        groups=defaultdict(list)
        for name,s in enumerate(last):
            groups[max(left-1,s)].append(name)
        prev=0
        mask=0
        for a in range(left,t+1):
            gain=T[a,t]-(T[a,t-1] if a<t else 0)
            d=gain-prev
            prev=gain
            pool=groups[a-1]
            assert 0<=d<=len(pool)
            choices=[sum(1<<k for k in c) for c in combinations(pool,d)]
            base=comb(len(pool),d)
            if history is not None:
                digit=choices.index(history[t]&sum(1<<k for k in pool))
                rank+=digit*size
            else:
                rank,digit=divmod(rank,base)
            mask |= choices[digit]
            size*=base
        result.append(mask)
        for k in range(m):
            if mask>>k&1:last[k]=t
    if history is None and rank:raise ValueError("unused index")
    assert table(result,L)==T
    return size,rank,tuple(result)

def trial(m,n,L):
    cells=defaultdict(list)
    for h in product(range(1<<m),repeat=n):
        cells[tuple(table(h,L).items())].append(h)
    for items,rows in cells.items():
        T=dict(items)
        indices=set()
        for h in rows:
            size,i,reconstructed=codec(m,n,L,T,h)
            assert size==len(rows) and reconstructed==h
            assert codec(m,n,L,T,rank=i)[2]==h
            indices.add(i)
        assert indices==set(range(len(rows)))
    return len(cells),max(map(len,cells.values()))

if __name__=='__main__':
    cases=0
    for m,nmax in [(1,4),(2,6),(3,4),(4,3)]:
        for n in range(1,nmax+1):
            for L in range(1,n+1):
                count,largest=trial(m,n,L)
                if (m,n)==(3,4):print(m,n,L,count,largest)
                cases+=1
    # Two exclusive ends separated by a shared slot.
    assert len({tuple(table(h,3).values()) for h in product((1,2),(3,),(1,2))})==1
    # The same possible/certain answers conceal different counts for three names.
    def flags(mask):
        k=table((mask,),1)[0,0]
        return (k>0,k==3)
    assert flags(1)==flags(3) and table((1,),1)!=table((3,),1)
    # A fixed eligibility rule eliminates one of the otherwise valid senders.
    assert codec(3,1,1,{(0,0):1})[0]==3
    assert len([mask for mask in (1,2,4) if not mask&4])==2
    # With a named observer fixed in advance, only two answers for this singleton.
    assert len({h&1 for h in (1,2,4)})==2
    try:codec(3,1,1,{(0,0):1},rank=3)
    except ValueError:pass
    else:raise AssertionError('spare index accepted')
    print('PASS',cases)
