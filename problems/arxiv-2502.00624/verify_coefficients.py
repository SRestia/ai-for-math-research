"""Check the finite Stirling sum against original Hurwitz values over Q."""

from fractions import Fraction as Q
from math import comb, factorial


def special_numbers(order):
    bernoulli = [Q(1)]
    stirling = [[1]]
    for n in range(1, order + 1):
        bernoulli.append(-sum(comb(n + 1, k) * bernoulli[k] for k in range(n)) / (n + 1))
        row = stirling[-1] + [0]
        stirling.append([0] + [k * row[k] + row[k - 1] for k in range(1, n + 1)])
    return bernoulli, stirling


def bernoulli_polynomial(n, x, numbers):
    return sum(comb(n, k) * numbers[k] * x ** (n - k) for k in range(n + 1))


def coefficient(m, j, stirling):
    return sum(
        Q((-1) ** (k - j - 1) * comb(k - 1, j) * factorial(k) * stirling[m + 1][k],
          2**k * factorial(j + 1))
        for k in range(j + 1, m + 2)
    )


def check(max_m):
    bernoulli, stirling = special_numbers(max_m + 1)
    total_entries = 0
    total_values = 0
    for m in range(max_m + 1):
        row = [coefficient(m, j, stirling) for j in range(m + 1)]
        for j, a in enumerate(row):
            if (m - j) % 2:
                assert a == 0
            else:
                assert (-1) ** ((m - j) // 2) * a > 0
        total_entries += len(row)
        # Both sides have degree m. These m+1 values check the entire row identity.
        for z in range(m + 1):
            b0 = bernoulli_polynomial(m + 1, Q(z + 1, 2), bernoulli)
            b1 = bernoulli_polynomial(m + 1, Q(z + 2, 2), bernoulli)
            target = (b1 - b0) * Q(2**m, m + 1)
            polynomial = [
                sum(2**k * comb(j, k) * comb(z, k) for k in range(min(j, z) + 1))
                for j in range(m + 1)
            ]
            assert target == sum(a * factorial(j) * polynomial[j] for j, a in enumerate(row))
            total_values += 1
    print(f"Verified rows 0 through {max_m}, {total_entries} coefficients, "
          f"{total_values} exact polynomial evaluations.")


if __name__ == "__main__":
    check(36)
