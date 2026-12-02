"""Recompute the first two constants and the first-resonance critical branch.

Requires mpmath. The sign test here uses the defining fractional integral.
"""

import mpmath as mp


def constants():
    period = 2 * mp.pi

    def integrand(w):
        return 2 * mp.sin(period * w / 2) ** 2 / w

    j = mp.quad(integrand, [0, 1])
    j_log = mp.quad(lambda w: -mp.log(w) * integrand(w), [0, 1])
    first = period**2 / (2 * j)
    displacement = period + first * mp.si(period)
    second = (period**4 / 8 - first**2 * j_log - displacement**2 / 2) / j
    return first, second, displacement


def critical_point(p, first, second, displacement):
    """Integrate the Caputo sign and its x derivative after removing the weight."""
    p = mp.mpf(p)

    def equations(alpha, x):
        power = 1 / (1 - alpha)

        def derivatives(y):
            u = x * (1 - y**power)
            z = 1 + mp.j * u / p
            first_derivative = -(z ** (-p - 1)).imag
            second_derivative = (1 + 1 / p) * (z ** (-p - 2)).real
            return first_derivative, u * second_derivative

        # The imaginary component integrates u*g''(u). Once the real
        # component (the integral of g') vanishes, these equations impose H_x=0.
        def complex_integrand(y):
            g1, ug2 = derivatives(y)
            return mp.mpc(g1, ug2)

        integral = mp.quad(complex_integrand, [0, 1])
        return integral.real, integral.imag

    initial = (first / p + second / p**2, 2 * mp.pi - displacement / p)
    return mp.findroot(equations, initial, tol=mp.mpf("1e-25"))


if __name__ == "__main__":
    mp.mp.dps = 35
    c, d, shift = constants()
    print("C =", mp.nstr(c, 24))
    print("D =", mp.nstr(d, 24))
    print("L + C Si(L) =", mp.nstr(shift, 24))
    print("p     critical order          p^2(a-C/p)       p(L-s)")
    for p in (200, 1000, 5000):
        order, resonance = critical_point(p, c, d, shift)
        observed_d = p**2 * (order - c / p)
        observed_shift = p * (2 * mp.pi - resonance)
        print(
            f"{p:<5} {mp.nstr(order, 16):>21}"
            f" {mp.nstr(observed_d, 12):>17} {mp.nstr(observed_shift, 12):>16}"
        )
