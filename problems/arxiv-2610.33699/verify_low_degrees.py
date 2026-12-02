"""Arb certificate for the determining critical points of the two lowest degrees."""

from functools import lru_cache
from fractions import Fraction
from math import comb, factorial, prod

from flint import acb, arb, ctx, fmpq


ctx.prec = 100


def ball(q):
    q = Fraction(q)
    return arb(fmpq(q.numerator, q.denominator))


def norm_bound(p, order):
    # sup norm of H^(order), where H(x) = sum k^-4 h_p(x/k).
    return 2 * prod(range(p, p + order))


@lru_cache(maxsize=None)
def value(p, alpha, x, order, terms):
    """f and x derivatives, f = integral_0^1 H'(x(1-z^b)) dz, b=1/(1-alpha)."""
    x, alpha = ball(x), ball(alpha)
    c = 2-alpha
    unit = acb(0, 1)
    factor = -(-unit)**(order + 1) * prod(range(p, p + order + 1))
    moment = arb(factorial(order))
    for j in range(order):
        moment /= c+j
    result = arb(0)
    for k in range(1, terms+1):
        z = acb(0, -x/k)
        hyp = z.hypgeom_2f1(1+order, p+1+order, c+order)
        result += moment * (factor*hyp).real / k**(5+order)
    # The defining real integral bounds each term by the rising factorial.
    error = arb(prod(range(p, p + order + 1))) / ((4+order)*terms**(4+order))
    return result + arb(0,error)


def precise_value(p, alpha, x, order):
    """Sum the high-frequency tail by a certified binomial expansion."""
    x, alpha = ball(x), ball(alpha)
    terms, degree = 16, 48
    unit = acb(0, 1)
    rising = prod(range(p, p + order + 1))
    base = -(-unit)**(order+1) * rising
    moment = ball(factorial(order))
    for j in range(order):
        moment /= 2-alpha+j
    total = arb(0)
    for k in range(1, terms+1):
        z = acb(0, -x/k)
        hyp = z.hypgeom_2f1(1+order, p+1+order, 2-alpha+order)
        total += moment*(base*hyp).real / k**(5+order)
    for power in range(degree):
        coeff = (base*(-unit*x)**power).real * comb(p+order+power, power)
        total += coeff*moment*arb(5+order+power).zeta(terms+1)
        moment *= (order+power+1)/(2-alpha+order+power)
    ratio = x/(terms+1)
    assert ratio*(p+order+degree+1)/(degree+1) < ball(Fraction(1,2))
    tail = (2*rising*comb(p+order+degree,degree)*ratio**degree
            / ((4+order)*terms**(4+order)))
    return total + arb(0, tail)


def verify(p, low_text, high_text, xl, xr, center):
    low, high, xl, xr, center = map(Fraction, (low_text, high_text, xl, xr, center))
    amid = (low+high)/2
    assert high < Fraction(9,10)

    def positivity_on(left, right, order, threshold=0, depth=0):
        # Enclose at every x by linear interpolation at the endpoints; control
        # all alpha in the strip by differentiating the transformed integral.
        left_value = value(p, amid, left, order, 14)
        right_value = value(p, amid, right, order, 14)
        curvature = norm_bound(p, order+3)
        shift = order*norm_bound(p, order+1) + right*norm_bound(p, order+2)
        error = ball(curvature*(right-left)**2/8 + shift*(high-low)/2)
        if left_value > error+threshold and right_value > error+threshold:
            return 1
        if depth >= 20:
            raise ArithmeticError((p, float(left), float(right), order, left_value, error))
        mid = (left+right)/2
        return (positivity_on(left, mid, order, threshold, depth+1)
                + positivity_on(mid, right, order, threshold, depth+1))

    # For x <= 1/2 every summand has nonnegative underlying ordinary derivative.
    left_boxes = positivity_on(Fraction(1,2), xl, 0)
    right_boxes = positivity_on(xr, Fraction(40), 0)
    middle_boxes = positivity_on(xl, xr, 2, ball(Fraction(1,100)))
    # Lower tangent parabola on the entire central interval.
    base = precise_value(p, low, center, 0)
    slope = precise_value(p, low, center, 1)
    assert base - 50*slope**2 > 0, (base,slope)
    assert precise_value(p, high, center, 0) < 0
    print(f"p={p}, {low_text} < excess < {high_text}; certified subintervals: "
          f"{left_boxes}, {middle_boxes}, {right_boxes}", flush=True)


if __name__ == "__main__":
    verify(3, "0.86670425523798337996", "0.86670425523798337998",
           "1.65", "2.01", "1.82548537901517765784")
    verify(4, "0.79843547761568666122", "0.79843547761568666124",
           "1.13", "1.43", "1.27929003579869211224")
