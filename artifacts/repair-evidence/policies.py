"""Exhaust deterministic two-file actions and the records available to a later reader."""
from itertools import product
from collections import Counter

states=range(4)
def valid(s,a,extra):
    return s&a==s and (a^s).bit_count()<=extra

def allowed(extra):
    return [p for p in product(states,repeat=4) if all(valid(s,p[s],extra) for s in states)]

def load(p):
    return sum(8419*bool(a&2)+4624*bool(a&1) for a in p)

def need(ok):
    if not ok:raise ValueError('unexpected policy result')

def main():
    smallest=[min(len(set(p)) for p in allowed(r)) for r in range(3)]
    need(smallest==[4,2,1])
    print('minimum messages by spare writes',smallest)
    choice=[p for p in allowed(1) if len(set(p))==2]
    need(len(choice)==5)
    for p in choice:
        later=max(Counter(p).values())
        print(p,load(p),later,(later-1).bit_length())
    need(min(choice,key=load)==(1,1,3,3))
    need([p for p in choice if not p[0]]==[(0,3,3,3)])
    need([p for p in choice if max(Counter(p).values())==2]==[(1,1,3,3),(2,3,2,3)])
    # A first record may distinguish more cases than its action. Check every binary partition.
    for clean in (False,True):
        feasible=[]
        for code in product((0,1),repeat=4):
            if code[0]:continue
            for decode in product(states,repeat=2):
                if clean and decode[0]:continue
                if all(valid(s,decode[code[s]],1) for s in states):
                    feasible.append(code)
                    break
        need(set(feasible)==({(0,1,1,1)} if clean else {(0,1,1,1),(0,0,1,1),(0,1,0,1)}))
    print('PASS')

if __name__=='__main__':main()
