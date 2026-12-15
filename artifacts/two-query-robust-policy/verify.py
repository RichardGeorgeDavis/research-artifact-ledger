from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

queries = ('AU', 'AV', 'BU', 'BV')
states = tuple(product((0, 1), repeat=2))

def prob(q, y, x, theta):
    if q[0] == 'A':
        return F(int(y == x['UV'.index(q[1])])) if theta == 0 else F(1, 2)
    return F(3, 4) if y == x['UV'.index(q[1])] else F(1, 4)

def risk(first, second, theta, decoder=None):
    total = F(0)
    for y0, y1 in states:
        q1 = second[y0]
        joint = {x: F(1, 4) * prob(first, y0, x, theta) * prob(q1, y1, x, theta)
                 for x in states}
        if decoder is None:
            total += sum(min(sum(v for x, v in joint.items() if x[i] == 0),
                             sum(v for x, v in joint.items() if x[i] == 1))
                         for i in range(2)) / 2
        else:
            estimate = decoder(first, q1, y0, y1)
            total += sum(v * F(sum(a != b for a, b in zip(x, estimate)), 2)
                         for x, v in joint.items())
    return total

trees = []
for first in queries:
    remaining = tuple(q for q in queries if q != first)
    for second in product(remaining, repeat=2):
        trees.append((first, second, risk(first, second, 1)))

require(len(trees) == 36, 'tree count')
minimum = min(v for _, _, v in trees)
require(minimum == F(1, 4), 'theta-one minimum')
def direct(first, second, y0, y1):
    out = {first[1]: y0, second[1]: y1}
    return out['U'], out['V']
nominal = [risk('AU', ('AV', 'AV'), t, direct) for t in (0, 1)]
robust = [risk('BU', ('BV', 'BV'), t, direct) for t in (0, 1)]
require(nominal == [F(0), F(1, 2)], 'nominal risks')
require(robust == [F(1, 4), F(1, 4)], 'stable risks')
out = {
    'scope': 'two-bit fair-prior model, independent noises, mean bit error, budget 2',
    'deterministic_adaptive_query_trees': len(trees),
    'theta_1_optimal_decoding_minimum': str(minimum),
    'nominal_direct_risks_theta_0_1': list(map(str, nominal)),
    'stable_direct_risks_theta_0_1': list(map(str, robust)),
    'theta_1_tree_risks': [{'first': a, 'second_by_first_output': list(b), 'risk': str(v)}
                           for a, b, v in trees],
}
expected = json.loads(Path(__file__).with_name('expected.json').read_text())
require(out == expected, 'frozen enumeration mismatch')
print(json.dumps({'status': 'COMPLETE', 'trees': len(trees),
                  'theta_1_minimum': str(minimum),
                  'nominal_risks': list(map(str, nominal)),
                  'stable_risks': list(map(str, robust))}, indent=2))
