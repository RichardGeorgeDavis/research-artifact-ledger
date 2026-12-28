"""Python 3.10 or later, standard library only."""
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

worlds = ("123", "213", "132", "231")
pairs = list(combinations(worlds, 2))


def fixed(sources, required):
    # A pair is (source, row). A source can answer several different rows.
    cells = list(product(range(sources), range(3)))
    for size in range(len(cells)+1):
        for plan in combinations(cells, size):
            if all(len({s for s, i in plan if a[i] != b[i]}) >= required
                   for a, b in pairs):
                return size


def distance(a, b):
    return sum(i != j for i, j in zip(a, b))


def fourth(replies):
    options = [w for w in worlds if distance(w, replies) <= 1]
    if not options:
        return None, []
    if len(options) == 1:
        return None, options
    a, b = options
    assert distance(a, replies) == distance(b, replies) == 1
    return next(i for i in range(3) if a[i] != b[i]), options


def replay(w, fault, digit):
    replies = ''.join(digit if i == fault else v for i, v in enumerate(w))
    i, options = fourth(replies)
    if i is not None:
        value = digit if fault == 3 else w[i]
        options = [a for a in options if a[i] == value]
    assert options == [w]
    return 3 + int(i is not None)


assert 4 * (1 + 3 * 2) > 3**3
assert max(replay(w, f, d) for w in worlds for f in range(-1, 4)
           for d in "123") == 4
assert all(fourth(s)[0] is None or len(fourth(s)[1]) == 2
           for s in product("123", repeat=3))
assert fixed(3, 1) == 2 and fixed(3, 2) == 3
costs = [fixed(n, 3) for n in range(1, 6)]
assert costs == [None, None, 6, 5, 5]
print("truth 2, safe rejection 3, sequential correction 4, fixed correction 5")
print("fixed correction with 1 to 5 sources", costs)
