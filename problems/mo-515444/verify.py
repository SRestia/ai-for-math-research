"""Exclude all proper factor degrees for shifted Pascal characteristic polynomials."""

from argparse import ArgumentParser
from math import comb, isqrt
from flint import fmpz_mat, fmpz_poly, nmod_poly


def primes():
    p = 2
    while True:
        if all(p % d for d in range(2, isqrt(p) + 1)):
            yield p
        p += 1


def modular_factor_degrees(coefficients, p):
    polynomial = nmod_poly(coefficients, p)
    unit, factors = polynomial.factor()
    product = nmod_poly([int(unit)], p)
    degrees = 1  # Bit d is set if an available subproduct has degree d.
    for factor, exponent in factors:
        product *= factor ** exponent
        for _ in range(exponent):
            degrees |= degrees << factor.degree()
    assert product == polynomial
    return degrees


def main(last):
    # H_n has integer coefficients. The positivity-friendly sign convention is
    # H_n(x) = (-1)^n det(-x I - P_n) = T_{n+1}(x)/x.
    x = fmpz_poly([0, 1])
    h = fmpz_poly([1])
    max_prime = 0
    for n in range(1, last + 1):
        h = (x + 1) * h + x * h.derivative()
        coeffs = [int(v) for v in h.coeffs()]
        if n <= 32:
            # Independent characteristic polynomial of the original matrix.
            matrix = fmpz_mat([[comb(i + 1, j) for j in range(n)] for i in range(n)])
            c = matrix.charpoly()
            assert c == fmpz_poly([(-1) ** (n+j) * a for j, a in enumerate(coeffs)])
        possible = ((1 << (n // 2 + 1)) - 1) ^ 1
        for p in primes():
            if not possible:
                break
            if p > 1500:
                raise RuntimeError(f'Inconclusive for n={n}, possible degrees mask={possible:#x}')
            possible &= modular_factor_degrees(coeffs, p)
            max_prime = max(max_prime, p)
        if not n % 100:
            print(f'Certified n=1..{n}', flush=True)
    print(f'Certified n=1..{last}. Largest prime used: {max_prime}.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--last', type=int, default=256)
    main(parser.parse_args().last)
