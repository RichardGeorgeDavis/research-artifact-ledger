"""Finite priority tables, Python 3.10 or newer, no packages."""
from itertools import product
from math import comb

def test(bits,r):
    n=len(bits)-1
    by_record={}
    by_table={}
    deletions=set()
    notices=[(d,a) for d in range(1<<n) for a in range(1<<n)
             if not d&a and (d|a).bit_count()<=r]
    for s in range(1<<n):
        def winner(mask):
            m=mask|(1<<n)
            return (m&-m).bit_length()-1
        table={(d,a):bits[winner((s&~d)|a)] for d,a in notices}
        rows={}
        for d,a in notices:
            if a:continue
            j=next(i for i in range(n+1) if i==n or (s&~d)>>i&1)
            b=bits[j]
            cut=-1
            if d.bit_count()<r:
                cut=max((i for i in range(j) if bits[i]!=b),default=-1)
                recovered=max((i for i in range(n) if bits[i]!=b and
                    table[d&~(1<<i),1<<i]!=b),default=-1)
                assert cut==recovered
            rows[d]=(b,cut)
        for (d,a),answer in table.items():
            b,cut=rows[d]
            i=winner(a)
            assert answer==(bits[i] if i<=cut else b)
        t=tuple(table.values())
        key=tuple(rows.values())
        assert by_record.setdefault(key,t)==t and by_table.setdefault(t,key)==key
        deletions.add(tuple(b for b,_ in key))
    return len(by_table),len(deletions),len(notices)*(1<<n)

if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    cases=cells=0
    for n in range(1,7):
        for bits in product(range(2),repeat=n+1):
            counts=[]
            for r in range(n+1):
                size,old,work=test(bits,r)
                bound=sum(comb(n,k) for k in range(r+1))+comb(n-1,r)
                assert old<=size<=bound
                if all(x!=y for x,y in zip(bits,bits[1:])):assert size==bound
                counts.append(size)
                cases+=1
                cells+=work
            if bits in [(1,0,1,0,0),(0,1,0,1,0,1,0)]:
                print(''.join(map(str,bits[:-1])),counts)
    print('PASS',cases,cells)
