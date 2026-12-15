"""Verify the frozen selections, elementary prime labels and paired score intervals."""
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from itertools import accumulate
from math import ceil, gcd, isclose, isqrt
from pathlib import Path
from random import Random
from statistics import median
import json

def require(condition):
    if not condition:
        raise ValueError("Frozen comparison check failed")


HERE = Path(__file__).resolve().parent
expected = json.loads((HERE / "expected.json").read_text())
raw = (HERE / "selections.jsonl").read_bytes()
require(sha256(raw).hexdigest() == expected["selections_sha256"])
rows = [json.loads(line) for line in raw.splitlines()]
require(len(rows) == expected["rows"])

limit = 19_000_000
prime = bytearray(b"\x01") * (limit + 1)
prime[0:2] = b"\x00\x00"
for p in range(2, isqrt(limit) + 1):
    if prime[p]:
        prime[p*p:limit+1:p] = b"\x00" * ((limit-p*p)//p + 1)
origins = [p for p in range(11_000_001, 18_999_790) if prime[p]][::105]
require(origins == [row[0] for row in rows])
names = ("raw", "spectral", "first_wheel", "five_gap_median", "uniform")
hits = Counter()
yields = Counter()
covered = 0
uniform_expected = 0.0
difference = []
rng = Random(20261126)
for origin, *selected in rows:
    pool = []
    n = origin + 1
    while len(pool) < 8:
        if gcd(n, 210) == 1:
            pool.append(n)
        n += 1
    require(pool[-1] <= limit and all(n in pool for n in selected))
    prior = []
    p = origin
    while len(prior) < 5:
        p -= 1
        if prime[p]:
            prior.append(p)
    gaps = [a-b for a, b in zip([origin, *prior], prior)]
    require(selected[2] == pool[0])
    require(selected[3] == min(pool, key=lambda n: (abs(n-origin-median(gaps)), n)))
    require(selected[4] == pool[rng.randrange(8)])
    first = next((n for n in pool if prime[n]), None)
    covered += first is not None
    uniform_expected += sum(prime[n] for n in pool) / 8
    outcome = [int(n == first) for n in selected]
    difference.append(outcome[1] - outcome[0])
    for name, n, hit in zip(names, selected, outcome, strict=True):
        hits[name] += hit
        yields[name] += prime[n]

size = len(rows)
require(covered == size - expected["pool_miss_count"])
require(covered / size == expected["pool_coverage"])
for name in names:
    require(hits[name] / size == expected["top_one_exact_next_hit_rates"][name])
    require(yields[name] / size == expected["top_one_prime_value_rates"][name])
require(abs(uniform_expected / size - expected["uniform_expected_prime_value_rate"]) < 1e-12)
require(isclose(sum(difference) / size, expected["paired_spectral_minus_raw_exact_hit_rate"], rel_tol=0, abs_tol=1e-15))
prefix = [0, *accumulate(difference)]
intervals = {}
for width in (100, 200, 400):
    starts = range(size - width + 1)
    full = [prefix[i+width] - prefix[i] for i in starts]
    rem = size % width
    tail = [prefix[i+rem] - prefix[i] for i in starts]
    rng = Random(20261126)
    means = []
    for _ in range(10_000):
        total = sum(full[rng.randrange(len(starts))] for _ in range(size // width))
        if rem:
            total += tail[rng.randrange(len(starts))]
        means.append(total / size)
    means.sort()
    bounds = [means[ceil(q * len(means)) - 1] for q in (0.025, 0.975)]
    ref = (expected["paired_spectral_minus_raw_bootstrap_primary"] if width == 200
           else expected["paired_bootstrap_sensitivity"][str(width)])
    require(bounds == [ref["lower_95"], ref["upper_95"]])
    intervals[str(width)] = bounds
advance = (hits["spectral"] / size >= hits["raw"] / size + 0.01
           and intervals["200"][0] > 0
           and yields["spectral"] / size >= max(yields["first_wheel"], yields["five_gap_median"]) / size - 0.01)
require(advance == expected["advancement_rule_met"])
print(json.dumps({"status": "COMPLETE", "rows": size, "covered": covered, "exact_hits": hits,
                  "prime_outputs": yields, "intervals": intervals, "advance": advance}, indent=2))
