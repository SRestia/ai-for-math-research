"""Check the grand Motzkin formula against unfurled bridge enumeration."""

from itertools import accumulate, product
from math import comb, pi, sqrt


def enumerate_bridges(length):
    polynomial = [0] * (length // 2 + 1)
    for steps in product((-1, 0, 1), repeat=length):
        if sum(steps):
            continue
        heights = list(accumulate(steps, initial=0))
        matches = sum(
            heights[j] == heights[length - j]
            and heights[j + 1] == heights[length - j - 1]
            for j in range(length // 2)
        )
        polynomial[matches] += 1
    return polynomial


def trinomial_numbers(last):
    values = [1, 1]
    for n in range(1, last):
        value, remainder = divmod(
            (2 * n + 1) * values[n] + 3 * n * values[n - 1], n + 1
        )
        assert remainder == 0
        values.append(value)
    return values[:last + 1]


def coefficient_product(left, right, degree):
    return sum(left[i] * right[degree - i] for i in range(degree + 1))


def binomial_moment_counts(length, max_order):
    """Coefficients of (s-1)^r, obtained directly from H(z)(3zB(z))^r."""
    pairs = length // 2
    unweighted = trinomial_numbers(length)
    even = unweighted[::2]
    series = unweighted[length % 2::2]
    values = [series[pairs]]
    for r in range(1, max_order + 1):
        series = [
            3 * coefficient_product(even, series, j)
            for j in range(pairs - r + 1)
        ]
        values.append(series[pairs - r])
    return values


def polynomial_from_formula(length):
    moments = binomial_moment_counts(length, length // 2)
    return [
        sum(
            (-1) ** (r - k) * comb(r, k) * moments[r]
            for r in range(k, len(moments))
        )
        for k in range(len(moments))
    ]


def main():
    for length in range(13):
        direct = enumerate_bridges(length)
        formula = polynomial_from_formula(length)
        assert direct == formula, (length, direct, formula)
    print("Full polynomial agrees with direct bridge enumeration for N=0,...,12.")
    for length in (200, 201, 600, 601):
        count, singles, pairs = binomial_moment_counts(length, 2)
        mean = singles / count
        second_moment = (2 * pairs + singles) / count
        print(
            f"N={length}: mean/sqrt(N)={mean / sqrt(length):.6f}, "
            f"second moment/N={second_moment / length:.6f}"
        )
    print(f"Limits: mean/sqrt(N)={sqrt(pi / 48):.6f}, second moment/N={1/12:.6f}")


if __name__ == "__main__":
    main()
