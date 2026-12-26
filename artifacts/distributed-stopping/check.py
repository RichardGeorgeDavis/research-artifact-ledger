"""Independent finite comparison by action enumeration and decision-tree optimisation."""
from functools import lru_cache
from fractions import Fraction as Q

def solve(n):
    states=tuple(range(1<<n))
    @lru_cache(None)
    def leaf(cell):
        # Smallest worst excess of any common legal action. None if impossible.
        costs=[]
        for action in states:
            if all((s or not action) and (s & action)==s for s in cell):
                costs.append(max((action ^ s).bit_count() for s in cell))
        return min(costs,default=None)

    @lru_cache(None)
    def splits(cell):
        result=[]
        for i in range(n):
            left=tuple(s for s in cell if not s & (1<<i))
            right=tuple(s for s in cell if s & (1<<i))
            if left and right:result.append((left,right))
        return result

    def optimum(r,m,population):
        @lru_cache(None)
        def cost(cell):
            if len(cell)<=m and leaf(cell) is not None and leaf(cell)<=r:return 0
            return len(cell)+min(cost(a)+cost(b) for a,b in splits(cell))
        return Q(cost(population),len(population))

    count=0
    for r in range(n+1):
        for m in range(1,2**n+1):
            t=min(r,m.bit_length()-1,n)
            predicted=n-t+sum(Q(1,2**q) for q in range(n-t,n))
            actual=optimum(r,m,states)
            if actual!=predicted:raise ValueError(n,r,m,actual,predicted)
            count+=1
    if optimum(0,1,(0,2**n-1))!=1:raise ValueError('linked changes')
    if n==4 and optimum(2,4,states)!=Q(19,8):raise ValueError("four-file example")
    print(n,count,'r=1 M=2',optimum(1,2,states))
    return count

if __name__=='__main__':
    print('parameter cases',sum(solve(n) for n in range(1,7)))
