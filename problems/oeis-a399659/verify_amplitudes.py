"""Certified intervals for the first two positive-pole growth rates and amplitudes.

Requires python-flint. This script certifies two individual real poles. The
companion argument principle certificate counts all poles in the stated disk.
"""

from fractions import Fraction

from flint import arb, ctx, fmpq

ctx.prec = 192
DEPTH = 32


def rational(value):
    frac = Fraction(value)
    return arb(fmpq(frac.numerator, frac.denominator))


def check_interval(value, lower, upper):
    assert value > rational(lower) and value < rational(upper), value


def denominator(s):
    # Every real s here lies between 0.55 and 0.7. With q=s^2<1/2,
    # J_N=(1-q)^2 I + E_N and ||E_N|| <= 4*2^(-N) for N=32. Thus
    # J_N > I/8 and 0 < (J_N^-1)_00 < 8. Each row of J_N' has
    # absolute sum <= 30, using sum_{j>=0} (2j+1)/2^j=6. Hence
    # |((J_N^-1)_00)'| <= 8^2*30 < 2000. The large interval errors
    # are multiplied by the squares of the small Jacobi off-diagonals.
    check_interval(s, "0.55", "0.7")
    green = arb(0).union(arb(8))
    derivative = arb(-2000).union(arb(2000))
    q = s**2
    d = (1-q)**2
    d_prime = -4*s*(1-q)
    for j in range(DEPTH - 1, 0, -1):
        diagonal = d - s**(2*j+1)*(1+q)
        diagonal_prime = d_prime - (2*j+1)*s**(2*j)*(1+q) - 2*s**(2*j+2)
        coupling = s**(4*j+6)
        coupling_prime = (4*j+6)*s**(4*j+5)
        pivot = diagonal - coupling*green
        assert not pivot.contains(0), (j, pivot)
        pivot_prime = diagonal_prime - coupling_prime*green - coupling*derivative
        green = 1/pivot
        derivative = -pivot_prime*green**2
    value = 1-q-s-s**6*green
    slope = -2*s-1-6*s**5*green-s**6*derivative
    return value, slope


CASES = (
    ("0.55885061805860623021", "0.55885061805860623022",
     "2.3482375627735", "2.3482375627738", "0.16242815938", "0.16242815941"),
    ("0.68215407558792298156", "0.68215407558792298157",
     "2.1480985532164", "2.1480985532167", "0.02991086157", "0.02991086160"),
)


def main():
    for i, (s_lo, s_hi, mu_lo, mu_hi, c_lo, c_hi) in enumerate(CASES, 1):
        left, right = rational(s_lo), rational(s_hi)
        assert denominator(left)[0] > 0 and denominator(right)[0] < 0
        s = left.union(right)
        _, slope = denominator(s)
        assert slope < 0
        q = s**2
        x = s/(1+q)
        x_prime = (1-q)/(1+q)**2
        mu = 1/x
        amplitude = -(1-q**2)*x_prime/(x*slope)
        check_interval(mu, mu_lo, mu_hi)
        check_interval(amplitude, c_lo, c_hi)
        print(f"Pole {i}: {mu_lo} < mu < {mu_hi}, {c_lo} < C < {c_hi}")


if __name__ == "__main__":
    main()
