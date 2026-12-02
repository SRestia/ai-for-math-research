"""Exact small base cases for the uniform factor-count lower bound.

Requires python-flint. Matrices and factors are over the integers; by
Gauss's lemma the monic irreducible factors are the rational ones as well.
"""

from math import comb

from flint import fmpz_mat, fmpz_poly


def reversal_blocks(degree):
    """Restrict f(x+y,y)+f(x,x+y) to the two variable-swap eigenspaces."""
    def entry(row, col):
        upper = comb(col, row) if row <= col else 0
        lower = comb(degree - col, row - col) if row >= col else 0
        return upper + lower

    for sign in (1, -1):
        count = (degree + 1) // 2 + int(sign == 1 and degree % 2 == 0)
        if count == 0:
            continue
        rows = []
        for row in range(count):
            values = []
            for col in range(count):
                paired = degree - col
                value = entry(row, col)
                if paired != col:
                    value += sign * entry(row, paired)
                values.append(value)
            rows.append(values)
        yield fmpz_mat(rows)


def dense_boolean(n):
    size = 1 << n
    return fmpz_mat([[int((i & j) == i) + int((i & j) == j)
                      for j in range(size)] for i in range(size)])


def base_cases(last=15):
    polys = []
    seen = [set(), set()]
    counts = []
    for n in range(last + 1):
        full = fmpz_poly([1])
        for block in reversal_blocks(n):
            poly = block.charpoly()
            full *= poly
            unit, factors = poly.factor()
            assert unit == 1
            for factor, _ in factors:
                seen[n % 2].add(tuple(map(int, factor.coeffs())))
        polys.append(full)
        if n <= 5:
            assembled = fmpz_poly([1])
            for j in range(n // 2 + 1):
                multiplicity = comb(n, j) - (comb(n, j - 1) if j else 0)
                assembled *= polys[n - 2*j] ** multiplicity
            assert assembled == dense_boolean(n).charpoly()
        counts.append(len(seen[n % 2]))
        if n >= 2:
            assert counts[-1] == n + 1, (n, counts[-1])
    return counts


if __name__ == "__main__":
    print("Distinct rational factors at n=0,...,15:", base_cases())
