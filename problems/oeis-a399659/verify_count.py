"""Certified counts of positive poles of OEIS A399659 below 1/(2 cosh(t))."""

from argparse import ArgumentParser
from math import log
from flint import arb, ctx


def inertia(diagonal, correction):
    """Sturm LDL pivots, using ball arithmetic throughout."""
    pivot = None
    count = 0
    for j, d in enumerate(diagonal):
        if j == len(diagonal) - 1:
            d -= correction  # A fresh Arb number is produced by subtraction.
        pivot = d if pivot is None else d - 1 / pivot
        if pivot < 0:
            count += 1
        elif not pivot > 0:
            return None
    return count


def enclosure(t_string, bits, extra):
    with ctx.workprec(bits):
        t = arb(t_string)
        if not t > 0:
            raise ValueError('t must be strictly positive')
        e = t.exp()
        ratio = e * e
        diagonal = [ratio - e - 1]
        amplitude = 4 * t.sinh() ** 2 * ratio
        center = 2 * t.cosh()
        while not amplitude - center > 3:
            diagonal.append(amplitude - center)
            amplitude *= ratio
        for _ in range(extra):
            diagonal.append(amplitude - center)
            amplitude *= ratio
        # Every omitted tail has diagonal >3, hence spectrum >1. Its Schur
        # correction on the last retained diagonal belongs to [0,1].
        return inertia(diagonal, 0), inertia(diagonal, 1), len(diagonal)


def count(t_string):
    for bits in [128, 512, 2048, 8192, 32768]:
        for extra in [6, 18, 50]:
            low, high, size = enclosure(t_string, bits, extra)
            if low is not None and low == high:
                return low, size, bits
            if low is None or high is None:
                break
    raise ArithmeticError(f'Inconclusive at t={t_string}.')


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('t', nargs='*', default=['0.1', '0.05', '0.02', '0.01', '0.005'])
    for arg in parser.parse_args().t:
        n, size, bits = count(arg)
        t = float(arg)
        # The residual is only a numerical illustration, the count is certified.
        print(f't={arg}: N={n}, cutoff={size}, bits={bits}, '
              f't*N-log(1/t)={t*n-log(1/t):.6f}')
