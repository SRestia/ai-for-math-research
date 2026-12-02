"""Exact checks for the single-cycle formulas in README.md."""

from fractions import Fraction
from itertools import product
from math import comb


def coefficients(n, cycle_length):
    return [comb(n, j) - comb(n - cycle_length + 1, j) for j in range(n + 1)]


def modes_and_mean(coeffs):
    largest = max(coeffs)
    modes = [i for i, value in enumerate(coeffs) if value == largest]
    mean = Fraction(sum(i * c for i, c in enumerate(coeffs)), sum(coeffs))
    return modes, mean


def check_polynomial_from_colorings():
    # A 4-cycle with two dependent choices of pendant vertices forming a path.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (4, 5)]
    coeffs = coefficients(6, 4)
    for q in range(1, 6):
        count = sum(
            all(color[u] != color[v] for u, v in edges)
            for color in product(range(q), repeat=6)
        )
        assert count == sum(c * (-q) ** i for i, c in enumerate(coeffs))


def check_formulas(limit):
    greatest = Fraction(0)
    witness = None
    count = 0
    for n in range(3, limit + 1):
        for length in range(3, n + 1):
            d = length - 1
            modes, mean = modes_and_mean(coefficients(n, length))
            expected = [(n + 1) // 2]
            if n % 2 and n - d < n // 2:
                expected.insert(0, n // 2)
            assert modes == expected
            assert mean == Fraction(n, 2) + Fraction(d, 2 * (2**d - 1))
            error = max(abs(m - mean) for m in modes)
            if error > greatest:
                greatest = error
                witness = n, length, modes
            count += 1
    assert greatest == Fraction(19, 30)
    return count, greatest, witness


if __name__ == "__main__":
    check_polynomial_from_colorings()
    count, greatest, witness = check_formulas(120)
    print(f"Verified {count} pairs (n, cycle length); maximum = {greatest}, first example = {witness}")
