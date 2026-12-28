"""Exhaust fixed subsets and adaptive trees on the shared-exception example."""
from itertools import permutations, product, combinations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions required")


def cost(pool):
    def works(q):
        return len({tuple(w[i] for i in q) for w in pool}) == len(pool)

    n = len(pool[0])
    fixed = next(k for k in range(n+1)
                 if any(works(q) for q in combinations(range(n), k)))

    @lru_cache(None)
    def depth(ws):
        if len(ws) == 1:
            return 0
        splits = []
        for i in range(n):
            replies = {w[i] for w in ws}
            if len(replies) > 1:
                splits.append(max(depth(tuple(w for w in ws if w[i] == j))
                                  for j in replies))
        return 1 + min(splits)
    return fixed, depth(pool)


def outside(w):
    return sum(j != i and not (i % 3 < 2 and j == i+1)
               for i, j in enumerate(w))


def flags(w):
    return tuple(i == j for i, j in enumerate(w))


local = tuple(w for w in permutations(range(3)) if outside(w) <= 1)
assert len(local) == 4
for m in range(1, 6):
    pool = tuple(tuple(3*b+j for b, part in enumerate(parts) for j in part)
                 for parts in product(local, repeat=m) if sum(map(outside, parts)) <= 1)
    if m <= 3:
        assert set(pool) == {w for w in permutations(range(3*m)) if outside(w) <= 1}
    assert len({flags(w) for w in pool}) == len(pool) == 1+3*m
    result = cost(pool)
    assert result == (2*m, m+1)
    print(m, len(pool), *result)
assert cost(tuple(tuple(3*b+j for b, part in enumerate(parts) for j in part)
                  for parts in product(local, repeat=2))) == (4, 4)
print("PASS")
