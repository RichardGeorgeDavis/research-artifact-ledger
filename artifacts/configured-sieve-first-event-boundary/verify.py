from fractions import Fraction as Q
from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def modpower(base, exponent, modulus):
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result


for k, m in ((519, 145), (2013, 320)):
    n = k * 2**m + 1
    require(k % 2 == 1 and 0 < k < 2**m, "Proth conditions")
    require(n % 210 == 199, "residue")
    require(pow(7, (n - 1) // 2, n) == n - 1, "certificate")
    require(modpower(7, (n - 1) // 2, n) == n - 1, "independent power")
    require([h for h in range(1, 100) if gcd(n + h, 210) == 1][:8]
            == [10, 12, 22, 24, 28, 30, 34, 40], "wheel")
    print(f"Proth certificate verified for {k}*2^{m}+1")

r = Q(9, 10) * Q(77, 16) * Q(101, 100)
earlier = Q(909, 1000) * Q(1001, 1000)
require(r == Q(69993, 16000), "joint constant")
require(earlier == Q(909909, 1000000), "earlier constant")
require(1 - 2*r/100 - earlier == Q(10399, 4000000), "first gap")
require(1 - 2*r/220 == Q(153637, 160000), "second lower bound")
require(1 - 2*r/220 - Q(24, 25) == Q(37, 160000), "second gap")
require(Q(56, 81) > Q(11, 16) and 145*Q(56, 81) > 100
        and 320*Q(56, 81) > 220, "log bounds")
print("Exact rational comparisons verified")
