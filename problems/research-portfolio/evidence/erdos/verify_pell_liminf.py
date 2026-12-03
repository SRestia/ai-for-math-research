"""Exact certificate for the upper bound on Sun's Pell representation liminf."""

from fractions import Fraction
from math import gcd, isqrt, prod

PERIOD = 720
CONGRUENCES = (
    (2, 0), (3, 1), (5, 0), (7, 3), (11, 3), (17, 5), (19, 13),
    (29, 28), (31, 29), (41, 5), (59, 53), (73, 16), (179, 12),
    (197, 168), (199, 11), (241, 222), (269, 177), (601, 188),
    (1009, 154), (1153, 29), (2281, 1142), (2699, 232),
    (5521, 29), (6481, 5834), (24121, 23111), (57601, 15332),
    (238321, 63468), (629819, 602381), (662401, 0),
)


def certificate():
    primes = [p for p, _ in CONGRUENCES]
    assert len(primes) == len(set(primes))
    assert all(p >= 2 and all(p % d for d in range(2, isqrt(p) + 1)) for p in primes)
    modulus = prod(primes)
    totient = prod(p - 1 for p in primes)
    residue = sum(r * (modulus // p) * pow(modulus // p, -1, p)
                  for p, r in CONGRUENCES) % modulus
    assert all(residue % p == r for p, r in CONGRUENCES)

    pell = []
    a, b = 0, 1
    for _ in range(PERIOD):
        pell.append(a)
        a, b = b, (2 * b + a) % modulus
    assert (a, b) == (0, 1)
    allowed = sum(gcd(residue - s - 2 * t, modulus) == 1 for s in pell for t in pell)
    assert allowed == 30_850
    rational_factor = Fraction(allowed * modulus, PERIOD**2 * totient)

    # sqrt(2)-1 > u. Since log(1+sqrt(2)) = 2*atanh(sqrt(2)-1),
    # a positive truncation of the atanh series is a rigorous lower bound.
    u = Fraction(41421, 100000)
    assert (1 + u)**2 < 2
    log_lower = 2 * sum(u**j / j for j in (1, 3, 5, 7, 9))
    bound = rational_factor / log_lower**2
    assert bound < Fraction(482, 1000) < Fraction(3, 5)
    print("modulus", modulus)
    print("residue", residue)
    print("totient", totient)
    print("period", PERIOD)
    print("coprime ordered pairs", allowed, "of", PERIOD**2)
    print("rational multiplier", rational_factor)
    print("Certified liminf upper bound: < 482/1000 < 3/5.")


if __name__ == "__main__":
    certificate()
