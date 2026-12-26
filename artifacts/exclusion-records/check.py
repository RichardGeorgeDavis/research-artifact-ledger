"""Finite checks of exclusion records. Python 3.10+, assertions required."""
from itertools import combinations
from math import comb
if not __debug__: raise RuntimeError('Enable assertions')

def solve(n,t,r):
    names=range(1<<n)
    supports=[s for s in names if s.bit_count()>=t]
    questions=[e for e in names if e.bit_count()<=r]
    tables={}
    by_size={}
    for s in supports:
        row=tuple((s&~e).bit_count()>=t for e in questions)
        tables.setdefault(row,[]).append(s)
        # For guaranteed supporters, do not treat an invalid question as a reply.
        message=min(s.bit_count()-t,r)
        decoder=by_size.setdefault(message,{})
        for e,answer in zip(questions,row):
            if e&~s==0:
                assert decoder.setdefault(e,answer)==answer==(message>=e.bit_count())
    expected=sum(comb(n,k) for k in range(t,min(n+1,t+r)))+int(n>=t+r)
    assert len(tables)==expected
    for row,states in tables.items():
        if all(row):
            assert all(s.bit_count()>=t+r for s in states)
        else:
            assert len(states)==1
            smallest=min(e.bit_count() for e,y in zip(questions,row) if not y)
            recovered=0
            for e,y in zip(questions,row):
                if not y and e.bit_count()==smallest: recovered|=e
            assert recovered==states[0]
    chain=[(1<<k)-1 for k in range(t,min(n,t+r)+1)]
    for s,v in combinations(chain,2):
        assert any(not (e&~s or e&~v) and (s&~e).bit_count()<t<=(v&~e).bit_count()
                   for e in questions)
    assert len(chain)==len(by_size)==min(r,n-t)+1
    return len(tables),len(chain)

if __name__=='__main__':
    cases=0
    for n in range(1,9):
        for t in range(1,n+1):
            for r in range(n+1):
                a,b=solve(n,t,r)
                cases+=1
                if (n,t,r) in [(2,1,1),(5,3,2),(6,2,2)]:print(n,t,r,a,b)
    # Correcting two credits to one preserves a pass but changes the future answer.
    assert all(s.bit_count()>=1 for s in (3,2))
    assert [(s&~2).bit_count()>=1 for s in (3,2)]==[True,False]
    # One round cannot distinguish these states, a second distinct exclusion can.
    assert all(bool(3&~e)==bool(7&~e) for e in (0,1,2,4))
    assert bool(3&~3)!=bool(7&~3)
    print('PASS',cases)
