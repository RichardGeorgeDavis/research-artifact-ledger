"""Python 3.10+, no dependencies. One edge, fixed throughout."""
from itertools import combinations,product
from functools import lru_cache
if not __debug__: raise RuntimeError('enable assertions')
path=('','AB','BC','CD','DE')
ring=path+('EA',)
exposed={'A':('AB','EA'),'E':('DE','EA'),'P':('EA',),'Q':('AB',),'R':('CD',)}
worlds=tuple((b,e) for b,edges in enumerate((path,ring)) for e in edges)

def works(q,safe):
    replies={}
    for b,e in worlds:
        for t in product(*[(0,1) if e in exposed[k] else (b,) for k in q]):
            replies.setdefault(t,[]).append((b,e))
    return all(len({b for b,e in w})==1 or (safe and all(e for b,e in w))
               for w in replies.values())

def optimum(menu,safe):
    @lru_cache(None)
    def can(w,d):
        if len({b for b,e in w})==1 or (safe and all(e for b,e in w)):return True
        if not d:return False
        for k in menu:
            branches=[tuple((b,e) for b,e in w if b==r or e in exposed[k]) for r in (0,1)]
            if w not in branches and all(can(v,d-1) for v in branches):return True
        return False
    return next((d for d in range(len(menu)+1) if can(worlds,d)),None)

for menu in ('AE','AEP','AEPQ','AEPR','AEQR','AEPQR'):
    for safe in (False,True):
        solutions=[''.join(q) for n in range(len(menu)+1) for q in combinations(menu,n) if works(q,safe)]
        least=len(solutions[0]) if solutions else None
        print(menu,'refusal' if safe else 'exact',[q for q in solutions if len(q)==least],optimum(menu,safe))
