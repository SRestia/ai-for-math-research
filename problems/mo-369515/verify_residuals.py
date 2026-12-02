"""Certify irreducibility by intersecting possible monic-factor degrees modulo primes."""

import argparse
from itertools import count

from flint import fmpz, nmod_mat, nmod_poly

from verify_factor_floor import reversal_blocks


def special_roots(n, sign):
    if n % 2:
        s = (n + 1) // 2
        return {0: (s + 1) // 3, 1: int(sign == -1)}
    s = n // 2
    dimension = (2*s + 1 + sign) // 2
    rank = s // 3 + (1 + sign) // 2
    trace = ((-1)**s + sign) // 2
    return {1: (dimension - 2*rank - trace) // 2,
            -1: (dimension - 2*rank + trace) // 2}


def certificate(block, roots, max_primes):
    degree = block.nrows() - sum(roots.values())
    assert degree >= 0
    possible = (1 << (degree // 2 + 1)) - 2
    if not possible:
        return True, []
    evidence = []
    used = 0
    for p in count(10007, 2):
        if not fmpz(p).is_prime():
            continue
        used += 1
        x = nmod_poly([0, 1], p)
        poly = nmod_mat(block, p).charpoly()
        for root, mult in roots.items():
            poly, rem = divmod(poly, (x - root)**mult)
            assert not rem
        assert poly.degree() == degree
        degrees = 1
        for factor, mult in poly.factor()[1]:
            for _ in range(mult):
                degrees |= degrees << factor.degree()
        remaining = possible & degrees
        if remaining != possible:
            evidence.append(p)
            possible = remaining
        if not possible:
            return True, evidence
        if used >= max_primes:
            return False, [j for j in range(1, degree // 2 + 1) if possible >> j & 1]


def check(first, last, max_primes):
    misses = []
    for n in range(first, last + 1):
        results = []
        for sign, block in zip((1, -1), reversal_blocks(n)):
            ok, data = certificate(block, special_roots(n, sign), max_primes)
            if not ok:
                misses.append((n, sign, data))
            results.append(str(len(data)) if ok else "unresolved " + str(data))
        print(n, *results, flush=True)
    print("Unresolved (degree, sign, factor degrees):", misses, flush=True)
    return misses


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, default=16)
    parser.add_argument("--last", type=int, default=200)
    parser.add_argument("--primes", type=int, default=60)
    args = parser.parse_args()
    assert 2 <= args.first <= args.last and args.primes > 0
    check(args.first, args.last, args.primes)
