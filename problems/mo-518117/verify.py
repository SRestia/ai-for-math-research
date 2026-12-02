"""Exact finite checks for MathOverflow 518117. Run with Python 3.10+."""

from collections import Counter
from fractions import Fraction
from itertools import product


def parity_rows(modulus, first, second):
    """Twenty least nonnegative residues, written row by row, low bit first."""
    values = [first % modulus, second % modulus]
    while len(values) < 20:
        values.append((values[-2] - values[-1] ** 2) % modulus)
    return tuple(
        sum((values[5 * row + col] % 2) << col for col in range(5))
        for row in range(4)
    )


def distance(rows):
    """Weight of (u, uP), minimized over the 15 nonzero information words."""
    parity_words = [0]
    for row in rows:
        parity_words += [word ^ row for word in parity_words]
    return min(
        info.bit_count() + parity_words[info].bit_count()
        for info in range(1, 16)
    )


def main():
    census = Counter(distance(rows) for rows in product(range(32), repeat=4))
    assert census == {1: 125055, 2: 564721, 3: 348840, 4: 9960}
    print("Distance census:", dict(sorted(census.items())))
    print("Limiting optimal-seed fraction:", Fraction(census[4], 2**20))
    assert distance((14, 13, 11, 7)) == 4
    expected_best = {2: 2, 10: 2, 11: 4, 15: 3, 17: 3, 27: 4}
    for modulus, expected in expected_best.items():
        distances = Counter(
            distance(parity_rows(modulus, a, b))
            for a, b in product(range(modulus), repeat=2)
        )
        assert max(distances) == expected
        print(f"m={modulus:2d}  best={max(distances)}  optimal seeds={distances[4]}")


if __name__ == "__main__":
    main()
