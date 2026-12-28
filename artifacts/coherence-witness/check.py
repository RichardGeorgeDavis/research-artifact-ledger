"""Python 3.10 or later. States are 00, 01, 10, 11 in numeric order."""
from itertools import product

def transcripts(word,seen=(None,None),log=()):
    if not word:
        yield log
        return
    i=word[0]
    k=0 if seen[i] is None else seen[i][1]+1
    for pair in [(0,k),(1,k)]+([] if k==0 else [seen[i]]):
        new=list(seen)
        new[i]=pair
        yield from transcripts(word[1:],new,log+((i,*pair),))

def pins(log):
    rows=[]
    for j in range(len(log)):
        row={}
        for i,b,t in log[:j+1]:
            if (i,b,t) in log[j:]:
                row[i]=b
        rows.append(row)
    return rows

def forced(rows,target):
    return any(all(x in target for x in range(4)
                   if all(x>>i&1==b for i,b in row.items())) for row in rows)

def inevitable(log,target):
    # Reachability in the graph of states that avoid target, crossing one read gap at a time.
    possible=set(range(4))-target
    states=possible.copy()
    for j,(i,b,t) in enumerate(log):
        if j:
            frozen={a for a,v,u in set(log[:j]) & set(log[j:])}
            queue=list(states)
            while queue:
                x=queue.pop()
                for a in {0,1}-frozen:
                    y=x^(1<<a)
                    if y in possible and y not in states:
                        states.add(y)
                        queue.append(y)
        states={x for x in states if x>>i&1==b}
    return not states

def monotone_after_flips(target):
    return any(all((y^mask) in target for x in range(4) if (x^mask) in target
                   for y in range(4) if x&y==x) for mask in range(4))

if __name__=='__main__':
    if not __debug__:raise ValueError('Enable assertions')
    tests=extra=logs=0
    targets=[{i for i in range(4) if m>>i&1} for m in range(16)]
    unate=[monotone_after_flips(t) for t in targets]
    assert sum(unate)==14
    for n in range(1,5):
        for word in product(range(2),repeat=n):
            for log in transcripts(word):
                logs+=1
                rows=pins(log)
                for target,u in zip(targets,unate):
                    point=forced(rows,target)
                    always=inevitable(log,target)
                    assert not point or always
                    if u:assert point==always
                    extra+=always and not point
                    tests+=1
    example=((0,0,0),(1,1,0))
    assert inevitable(example,{1,2}) and not forced(pins(example),{1,2})
    # A=bit 0 says close, B=bit 1 says open. Fallback closes.
    answer=lambda s: int(not s&1 and bool(s&2))
    pair=lambda s:(answer(s),answer(s&2))
    for history,joint in [([0,2],False),([0,1,3],True)]:
        assert pair(history[0])[0]==0 and pair(history[-1])[1]==1
        assert ((0,1) in list(map(pair,history)))==joint
    log=((0,0,0),(1,0,0),(0,0,0),(1,1,1))
    assert forced(pins(log),{0,1,3}) and forced(pins(log),{2,3})
    assert not inevitable(log,{3})
    print('PASS',logs,tests,extra)
