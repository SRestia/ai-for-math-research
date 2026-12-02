"""Check the complete inverse against rows reconstructed from integer values."""

from fractions import Fraction
from math import comb
import sys


def row_coefficients(index):
    if index == 0:
        return [Fraction(1)]
    m = index - 1
    values = [sum(j**m for j in range(1, n+1)) - (n+1)**m for n in range(index+1)]
    result = [Fraction(0)] * (index+1)
    basis = [Fraction(1)]
    for k in range(index+1):
        for j, coeff in enumerate(basis):
            result[j] += values[0] * coeff
        values = [b-a for a, b in zip(values, values[1:])]
        # Replace binom(x,k) by binom(x,k+1).
        new = [Fraction(0)] * (len(basis)+1)
        for j, coeff in enumerate(basis):
            new[j] -= k * coeff / (k+1)
            new[j+1] += coeff / (k+1)
        basis = new
    return result


def check(d):
    fubini = [1]
    for n in range(1, d+1):
        fubini.append(sum(comb(n, j)*fubini[j] for j in range(n)))
    second = [Fraction(f-(-1)**n, 2) for n, f in enumerate(fubini)]
    direct = [row_coefficients(i) for i in range(d+1)]
    inverse = [[fubini[n]] + [comb(n,k-1)*second[n-k+1] for k in range(1,n+1)]
               for n in range(d+1)]
    for n in range(d+1):
        assert direct[n][n] == Fraction(1, n or 1)
        for k in range(n+1):
            assert sum(direct[n][j]*inverse[j][k] for j in range(k,n+1)) == int(n==k)
            assert sum(inverse[n][j]*direct[j][k] for j in range(k,n+1)) == int(n==k)
    print(f"Both products are the identity for all leading blocks up to {d+1} by {d+1}.")


if __name__ == "__main__":
    check(int(sys.argv[1]) if len(sys.argv)>1 else 30)
