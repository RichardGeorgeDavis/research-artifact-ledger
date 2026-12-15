from fractions import Fraction as F
from itertools import product
import json
import math
from pathlib import Path

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lengths_and_codes(q, n):
    require(n > 0 and sum(q) == 1 and min(q) > 0, "positive design law")
    words = []
    for y in product(range(3), repeat=n):
        prob = math.prod(q[i] for i in y)
        length = 0
        while (prob.numerator << length) < prob.denominator:
            length += 1
        words.append((length, y, prob))
    words.sort()
    code = 0
    previous = 0
    table = {}
    for length, y, prob in words:
        code <<= length - previous
        require(code < (1 << length), "Kraft overflow")
        table[y] = format(code, f"0{length}b") if length else ""
        code += 1
        previous = length
    codes = list(table.values())
    require(all(not b.startswith(a) for a in codes for b in codes if a != b), "prefix conflict")
    require(len(set(codes)) == len(codes), "duplicate code")
    reverse = {v: k for k, v in table.items()}
    require(all(reverse[table[y]] == y for _, y, _ in words), "round trip")
    return sum(prob * len(table[y]) for _, y, prob in words), len(table)

def experiment(e, n):
    p = 2 * e * (1-e)
    raw = F(0)
    cond = F(0)
    for x, a, b in product((0,1), repeat=3):
        r1, r2 = x ^ a, x ^ b
        z = r1 ^ r2
        weight = F(1,2) * (e if a else 1-e) * (e if b else 1-e)
        raw += weight * (1 + 2*z)
        cond += weight * (1 + z)
        require((r1 ^ z) == r2, "reconstruction")
        if z:
            require((r1 != x) != (r2 != x), "alert diagnosis")
    require(raw == 1+2*p and cond == 1+p, "per-use cost")
    out = {'epsilon': str(e), 'p': str(p), 'raw': str(raw), 'conditional': str(cond),
           'miss_probability': str(e*e)}
    if 0 < p <= F(1,2):
        expected, count = lengths_and_codes((1-p,p/2,p/2), n)
        require(expected < n*(F(1) + p) + 1, "coarse length bound")
        out.update(block_length=n, blocks=count, exact_iid_block_rate=str(expected/n),
                   iid_block_rate_float=float(expected/n))
    return out

cases = [experiment(e, 4) for e in (F(0), F(1,10), F(1,2))]
require(F(cases[1]['exact_iid_block_rate']) < F(59,50), "delayed rate improvement")
require(F(cases[2]['exact_iid_block_rate']) == F(3,2), "half-alert endpoint")
out = {'status':'COMPLETE', 'cases':cases}
expected = json.loads(Path(__file__).with_name('expected.json').read_text())
require(out == expected, 'frozen results')
print(json.dumps(out, indent=2))
