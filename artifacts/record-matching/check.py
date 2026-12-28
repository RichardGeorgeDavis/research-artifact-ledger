"""Synthetic record handover. Python 3.10+, standard library."""
from itertools import product, combinations

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def worlds(options, lower):
    for w in product(*[(*r, None) for r in options]):
        used = [j for j in w if j is not None]
        if len(used) == len(set(used)) >= lower:
            yield w


def cost(pool, question):
    rows = range(len(pool[0]))
    for size in range(len(pool[0]) + 1):
        for subset in combinations(rows, size):
            if all(question(a) == question(b) or any(a[i] != b[i] for i in subset)
                   for a, b in combinations(pool, 2)):
                return size


graph = [(0, 1), (0, 1), (1, 2), (2, 3)]
for lower, expected in [(0, (44, 0, 4, 2)), (3, (16, 0, 4, 2)), (4, (2, 2, 1, 0))]:
    pool = list(worlds(graph, lower))
    fixed = {i for i in range(4) if pool[0][i] is not None
             and all(w[i] == pool[0][i] for w in pool)}
    result = (len(pool), len(fixed), cost(pool, lambda w: w),
              cost(pool, lambda w: set(w[:2]) == {0, 1}))
    assert result == expected
    print(lower, result)

assert list(worlds([(0, 1), (0,)], 2)) == [(1, 0)]
assert set(worlds([(0, 1), (0, 1)], 2)) == {(0, 1), (1, 0)}
print('PASS')
