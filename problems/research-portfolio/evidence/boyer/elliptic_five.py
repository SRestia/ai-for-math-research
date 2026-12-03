"""Exact five-by-five row and column construction using rational 5-torsion."""

from fractions import Fraction as F
from itertools import permutations
from math import gcd, lcm, prod


def add(b, p, q):
    if p is None:
        return q
    if q is None:
        return p
    x, y = p
    u, v = q
    a1, a2, a3 = 1 - b, -b, -b
    if x == u and y + v + a1 * x + a3 == 0:
        return None
    if p == q:
        slope = (3*x*x + 2*a2*x - a1*y) / (2*y + a1*x + a3)
    else:
        slope = (v-y) / (u-x)
    xr = slope*slope + a1*slope - a2 - x - u
    return xr, -(slope + a1)*xr - (y - slope*x) - a3


def orbit(b, p):
    xs = []
    t = (F(0), F(0))
    for _ in range(5):
        if p is None:
            return ()
        xs.append(p[0])
        p = add(b, p, t)
    return xs


def square(b, p, q):
    u, v = orbit(b, p), orbit(b, q)
    if len(set(u)) != 5 or len(set(v)) != 5:
        return None
    entries = [a-d for a in u for d in v]
    if min(entries) <= 0 or len(set(entries)) < 25:
        return None
    factor = lcm(*(e.denominator for e in entries))
    rows = [[int(factor*(u[(i+j)%5] - v[2*(i-j)%5])) for j in range(5)] for i in range(5)]
    divisor = gcd(*(x for row in rows for x in row))
    return [[x//divisor for x in row] for row in rows]


def check(rows):
    lines = list(rows) + list(zip(*rows))
    assert len({sum(line) for line in lines}) == len({prod(line) for line in lines}) == 1
    assert len({x for row in rows for x in row}) == 25 and min(map(min, rows)) > 0
    total, product = sum(rows[0]), prod(rows[0])
    extra = []
    for perm in permutations(range(5)):
        diag = [row[j] for row, j in zip(rows, perm)]
        if sum(diag) == total and prod(diag) == product:
            extra.append(perm)
    return total, product, extra


if __name__ == "__main__":
    b = 15
    q = (F(-30), F(-180))
    p = add(b, q, q)
    assert p == (315, -3675)
    rows = square(b, p, q)
    total, product, qualifying = check(rows)
    assert (total, product, qualifying) == (2963389, 371867298844413491159040000, [])
    permuted = [[row[2*j % 5] for j in range(5)] for row in rows]
    diagonals = [[row[i] for i,row in enumerate(permuted)],
                 [row[4-i] for i,row in enumerate(permuted)]]
    assert all(sum(line) == total for line in diagonals)
    print("Ten equal sums and products verified. Reordered diagonal products:", [prod(d) for d in diagonals])
