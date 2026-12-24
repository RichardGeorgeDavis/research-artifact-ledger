"""Exhaust the four-coordinate handover problem. Python 3.10+, standard library."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache

pairs = tuple(combinations(range(4), 2))
words = tuple(product(range(2), repeat=4))

def partitions(items):
    if not items:
        yield ()
        return
    x, *rest = items
    for p in partitions(rest):
        yield ((x,),) + p
        for i, group in enumerate(p):
            yield p[:i] + (group + (x,),) + p[i+1:]

def projection(word, indices):
    return tuple(word[j] for j in indices)

def demand(p):
    return tuple(sorted({tuple(sorted(set().union(*group))) for group in p}))

@lru_cache(None)
def solve(groups):
    # A decoder is a table of four answers per symbol. Duplicate rows never help.
    targets = {g:{projection(w,g) for w in words} for g in groups}
    for size in range(max(map(len,targets.values())),17):
        for book in combinations(words,size):
            if all({projection(w,g) for w in book} == target for g,target in targets.items()):
                return book
    raise ValueError(groups)

def replay(p, book):
    for group in p:
        for data in words:
            # The middle observer sees only group and data, before the question.
            reply = next(w for w in book if all(w[j]==data[j] for s in group for j in s))
            for s in group:
                for j in s:
                    if reply[j]!=data[j]:
                        raise ValueError((data,s,j))

def main():
    results = {}
    counts = Counter()
    for p in partitions(pairs):
        groups = demand(p)
        book = solve(groups)
        replay(p,book)
        # With the pair retained, count distinct required answer tables in each group.
        side = max(len({tuple(x[j] for s in group for j in s) for x in words}) for group in p)
        k = len(p)
        counts[k]+=1
        best = results.get(k,(17,17))
        results[k] = min(best[0],len(book)),min(best[1],side)
    expected = [(16,16),(16,16),(8,8),(8,8),(8,8),(5,4)]
    if sum(counts.values())!=203 or [results[k] for k in range(1,7)]!=expected:
        raise ValueError((counts,results))
    print('Partitions by number of first messages:',[counts[k] for k in range(1,7)])
    print('Minimum reply alphabet (pair lost, pair retained):',expected)

if __name__=='__main__':
    main()
