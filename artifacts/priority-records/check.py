"""Exact finite check, Python 3.10+, no packages."""
from itertools import product
from math import comb

def record(bits, present, budget):
    live = [i for i in range(len(bits)-1) if present >> i & 1]
    live.append(len(bits)-1)
    prefix = []
    for end in range(1, min(len(live)-1, budget)+1):
        if bits[live[end]] != bits[live[end-1]]:
            prefix = live[:end]
    return tuple(prefix), bits[live[len(prefix)]]

def decode(bits, message, removed):
    prefix, terminal = message
    return next((bits[i] for i in prefix if not removed >> i & 1), terminal)

def check(bits, r):
    n = len(bits)-1
    table = {}
    inverse = {}
    queries = [x for x in range(1<<n) if x.bit_count() <= r]
    for p in range(1<<n):
        message = record(bits, p, r)
        answers = []
        for x in queries:
            survivors = (p & ~x) | (1<<n)
            result = bits[(survivors & -survivors).bit_length()-1]
            assert result == decode(bits, message, x)
            answers.append(result)
        key = tuple(answers)
        assert table.setdefault(key, message) == message
        assert inverse.setdefault(message, key) == key
    expected = 1 + int(bits.count(1-bits[-1]) > r) + sum(comb(j,k) for j,b in enumerate(bits[:-1])
        for k in range(r) if b != bits[-1] or bits[j+1:].count(1-b) > r-k-1)
    assert expected == len(table) == len(inverse)
    return expected, len(queries)*(1<<n)

if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    cases = tests = 0
    for n in range(7):
        for bits in product(range(2), repeat=n+1):
            row = []
            for r in range(n+1):
                size, count = check(bits, r)
                cases += 1
                tests += count
                row.append(size)
            if bits in [(1,0,1,0,0),(0,1,0,1,0,1,0)]:
                print(''.join(map(str,bits[:-1])), row)
    print('PASS', cases, tests)
