#!/usr/bin/env python3
"""Verify the finite D=1 periodic certificate shipped beside this script."""

import json
from collections import Counter, deque
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path


CERTIFICATE = Path(__file__).with_name("certificate-D1.json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(certificate):
    scope = certificate["scope"]
    d = Fraction(scope["D"])
    require(d == 1, "frozen D")

    factors = certificate["sieve"]["P"]
    require(len(factors) == len({p for p, _, _ in factors}), "duplicate prime")
    for p, u, v in factors:
        require(all(type(value) is int for value in (p, u, v)), "non-integer factor")
        require(p > 1 and all(p % divisor for divisor in range(2, isqrt(p) + 1)), "nonprime")
        require(p % 4 == 1 and u * u + v * v == p, "invalid split norm")
    q = prod(p for p, _, _ in factors)
    require(certificate["sieve"]["Q"] == q, "Q product")

    steps = {
        (dx, dy)
        for dx in range(-1, 2)
        for dy in range(-1, 2)
        if 0 < (dx * dx + dy * dy) * d.denominator**2 <= d.numerator**2
    }
    require(set(map(tuple, scope["steps"])) == steps, "step completeness")

    def eligible(x, y):
        for p, u, v in factors:
            for a, b in ((u, v), (u, -v)):
                if (a * x + b * y) % p == 0 and (a * y - b * x) % p == 0:
                    return False
        return True

    allowed = {
        (x, y)
        for x in range(q)
        for y in range(q)
        if eligible(x, y)
    }
    require(len(allowed) == certificate["sieve"]["allowed_residue_count"], "allowed count")

    covered = set()
    component_sizes = []
    neighbour_examinations = 0
    for component in certificate["potentials_certificate"]:
        root = tuple(component["root"])
        potentials = {}
        for x, y, tx, ty in component["potentials"]:
            require(all(type(value) is int for value in (x, y, tx, ty)), "non-integer potential")
            residue = (x, y)
            require(residue in allowed, "forbidden residue")
            require(residue not in potentials and residue not in covered, "duplicate residue")
            require(((root[0] + tx) % q, (root[1] + ty) % q) == residue, "potential congruence")
            potentials[residue] = (tx, ty)
        require(root in potentials and potentials[root] == (0, 0), "root potential")

        for (x, y), (tx, ty) in potentials.items():
            for dx, dy in steps:
                neighbour_examinations += 1
                neighbour = ((x + dx) % q, (y + dy) % q)
                if neighbour not in allowed:
                    continue
                require(neighbour in potentials, "missing endpoint or wrong component")
                require(potentials[neighbour] == (tx + dx, ty + dy), "nonzero winding")

        reached = {root}
        queue = deque([root])
        while queue:
            x, y = queue.popleft()
            for dx, dy in steps:
                neighbour = ((x + dx) % q, (y + dy) % q)
                if neighbour in potentials and neighbour not in reached:
                    reached.add(neighbour)
                    queue.append(neighbour)
        require(reached == potentials.keys(), "disconnected listed component")
        covered.update(potentials)
        component_sizes.append(len(potentials))

    require(covered == allowed, "component coverage")
    quotient = certificate["quotient"]
    require(quotient["component_count"] == len(component_sizes), "component count")
    require(quotient["component_sizes"] == sorted(component_sizes), "component sizes")
    maximum = max(component_sizes, default=0)
    require(quotient["max_component_size"] == maximum, "maximum component size")
    require(quotient["neighbour_examinations"] == neighbour_examinations, "operation count")

    exceptions = certificate["exceptions"]
    exceptional_primes = set()
    for _, u, v in factors:
        for a, b in ((u, v), (u, -v)):
            exceptional_primes.update(((a, b), (-b, a), (-a, -b), (b, -a)))
    f = exceptions["f_upper_bound"]
    delta = exceptions["Delta"]
    require(f >= len(exceptional_primes), "exception bound")
    require(delta == len(steps), "degree bound")

    original_bound = max(q * q, f * (1 + delta * q * q))
    refined_bound = max(maximum, f * (1 + delta * maximum))
    require(exceptions["safe_gaussian_prime_component_bound"] == original_bound, "original restoration bound")
    require(original_bound == 270416, "unexpected original bound")
    require(refined_bound == 37136, "unexpected refined bound")

    return {
        "Q": q,
        "allowed": len(allowed),
        "components": len(component_sizes),
        "maximum": maximum,
        "neighbour_examinations": neighbour_examinations,
        "original_bound": original_bound,
        "refined_bound": refined_bound,
        "size_histogram": sorted(Counter(component_sizes).items()),
    }


if __name__ == "__main__":
    with CERTIFICATE.open(encoding="utf-8") as source:
        result = check(json.load(source))
    print("PASS", json.dumps(result, sort_keys=True))
