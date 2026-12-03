"""Exact point counts for the N=1 Fourier kernel in He (2026), section 4."""

from math import gcd, isqrt


def quartic(u, v):
    return (v - 6 * u) ** 4 + (u * v) ** 2


def curve_size(p):
    roots_per_fourth_power = gcd(p - 1, 4)
    exponent = (p - 1) // roots_per_fourth_power
    # u = 0 gives v^4 = 1. For u != 0 write v = t*u.
    valid_slopes = sum(pow(quartic(1, t), exponent, p) == 1 for t in range(p))
    return roots_per_fourth_power * (1 + valid_slopes)


for p in (7, 11, 19, 31, 101, 251, 503, 1009, 10007):
    assert all(p % d != 0 for d in range(2, isqrt(p) + 1))
    size = curve_size(p)
    if p <= 251:
        assert size == sum(
            quartic(u, v) % p == 1 for u in range(p) for v in range(p)
        )
    # l=9, m=3. One summand contributes at least size^108/p^54.
    # Report the integer part of its ratio to p^45.
    print(p, size, size**108 // p**99)
