"""Numerical checks for the Gaussian moments and exact binomial sign reversals."""

from math import comb, exp, floor, fsum, log1p, sqrt


def gaussian_ratio(k):
    """Return S_k / H_k. Terms farther than 10 from the peak total < 1e-42."""
    x = sqrt(k / 2)
    center = floor(x)
    return fsum(
        (-1) ** j * exp(k * log1p((j - x) / x) - (j - x) * (j + x))
        for j in range(max(1, center - 10), center + 12)
    )


def exact_binomial_sign(m):
    k = 2 * m * (m + 1) + 1
    spacing = round(k / (2 * sqrt(2)))
    n = 2 * spacing**2
    # Drop the common positive factor 2**(-n) * spacing**k.
    value = sum(
        (-1) ** j * comb(n, n // 2 + j * spacing) * j**k
        for j in range(1, spacing + 1)
    )
    return (value > 0) - (value < 0)


def main():
    a, b = [
        2 * fsum(
            (-1) ** j * (j + 0.5)**power * exp(-2 * (j + 0.5)**2)
            for j in range(12)
        )
        for power in (1, 3)
    ]
    limit = sqrt(2) * (a / 2 - 2 * b / 3)
    print(f"Predicted liminf: {limit:.10f}")
    for k in range(1, 30001):
        expected = (-1) ** floor(sqrt(k / 2) + 0.5)
        assert expected * gaussian_ratio(k) > 0, k
    for m in (10, 50, 100, 500, 1000):
        k = 2 * m * (m + 1)
        near_limit = sqrt(k) * abs(gaussian_ratio(k))
        print(f"m={m}, scaled Gaussian magnitude={near_limit:.10f}")
        assert abs(near_limit - limit) < 1 / m**1.5
    for m in (2, 3, 4, 5, 6, 7, 8):
        k = 2 * m * (m + 1) + 1
        exact_sign = exact_binomial_sign(m)
        assert exact_sign == (-1) ** m
        assert exact_sign * gaussian_ratio(k) < 0
    print("Gaussian signs checked for k=1..30000; exact binomial reversals for m=2..8.")


if __name__ == "__main__":
    main()
