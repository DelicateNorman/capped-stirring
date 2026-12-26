"""Exact rational enclosure for the trial-path integral. No dependencies."""

from math import isqrt
from fractions import Fraction

S = 10**14


def root(n, d, upper):
    r = isqrt(n * S**2 // d)
    assert d * r**2 <= n * S**2 < d * (r + 1) ** 2
    return r + int(upper)


def bound(m, n, upper):
    # r=R/4, z=k/n.  Weight polynomial integrated, not sampled.
    assert m % 2 == 0
    masses = []
    for k in range(n):

        def diff(p):
            return (k + 1) ** p - k**p

        a = 105 * n**6 + 35 * n**4 * diff(3) - 21 * n * n * diff(5) - 15 * diff(7)
        b = (k + int(not upper)) ** 2
        assert a > 0
        masses.append((a * m * m * S, b * n * n, b * b))
    assert sum(x for x, _, _ in masses) == 104 * n**7 * m * m * S

    def prefactor(i):
        return i * (3 * m - 2 * i) ** 2

    elapsed = 0
    for j in range(m):
        g = m - j - int(upper)
        u, v, w = m * m * n**4, g * (2 * m - g), g * g
        # Integer sum with common denominator 105 n^3 S.
        summed = sum(a // (u + v * b + w * c) for a, b, c in masses)
        if upper:
            summed += n
        factor = (max if upper else min)(prefactor(j), prefactor(j + 1))
        rate = root(factor * summed, 105 * n**3 * S * m**3, upper)
        elapsed += max(S, rate)
    return Fraction(4 * elapsed, m * S) - Fraction(root(512, 27, not upper), S)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    lo, hi = [bound(2048, 1024, upper) for upper in (False, True)]
    print("trial penalty coefficient", lo, hi)
    print("decimal approximations", float(lo), float(hi))
    assert Fraction(26, 100) < lo < hi < Fraction(53, 200)
