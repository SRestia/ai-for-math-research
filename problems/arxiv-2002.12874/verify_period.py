"""Compare contour quadrature with direct enumeration of labelled paired walks."""

from collections import defaultdict
from fractions import Fraction
import mpmath as mp


def finite_series(s, z, length):
    table = {(0, 0): 1}
    total = Fraction(1)
    for n in range(1, length + 1):
        updated = defaultdict(int)
        for (a, b), weight in table.items():
            for dx in (-1, 1):
                for dy in (-1, 1):
                    if a + dx >= 0 and b + dy >= 0:
                        mark = s if a == b and dx == dy else 1
                        updated[a + dx, b + dy] += mark * weight
        table = updated
        total += z**n * sum(weight for (a, b), weight in table.items() if a == b)
    return total


def contour(s, z, nodes):
    def resolvent(w):
        delta = w * mp.sqrt(1 - 4 * z**2 / w**2)
        r = 2 * z / (w + delta)
        f = s / (delta + (s - 1) * (w - 1))
        a = 1 - 1 / s
        return (f, f * r,
                (1 + a * (1 - 2 * z) * f) / (w - 2 * z),
                (1 + a * (1 - 2 * z) * f * r) / (w - 2 * z))

    value = mp.mpc(0)
    for j in range(nodes):
        w = mp.exp(2j * mp.pi * j / nodes) / 2
        _, f1, _, u1 = resolvent(w)
        f0, _, u0, _ = resolvent(1 - w)
        value += w * (u1 * f0 - f1 * u0) / s
    return value / nodes


def to_mp(q):
    return mp.mpf(q.numerator) / q.denominator


if __name__ == "__main__":
    mp.mp.dps = 60
    for s, z in ((Fraction(11, 10), Fraction(1, 25)),
                 (Fraction(9, 10), Fraction(-1, 20)),
                 (Fraction(21, 20), Fraction(1, 30))):
        n = 30
        exact = finite_series(s, z, n)
        value = contour(to_mp(s), to_mp(z), 240)
        ratio = 4 * max(1, abs(s)) * abs(z)
        bound = ratio ** (n + 1) / (1 - ratio)
        difference = abs(value - to_mp(exact))
        assert difference < to_mp(bound) + mp.mpf("1e-45")
        print(f"s={s}, z={z}, difference={mp.nstr(difference, 5)},"
              f" omitted-series bound={mp.nstr(to_mp(bound), 5)}")
