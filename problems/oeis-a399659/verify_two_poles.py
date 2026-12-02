"""Certified pole count for A399659 on |x| <= 47/100, using python-flint."""

from flint import acb, arb, ctx


ctx.prec = 160
RADIUS = arb(47) / 100
DEPTH = 24


def pencil(x):
    s = 2 * x / (1 + (1 - 4 * x*x).sqrt())
    q = s*s
    c = (1 - q)**2
    return s, q, c


def check_tail():
    # |s(x)| <= s(47/100) by its nonnegative Catalan coefficients.
    rho = arb(71) / 100
    assert 2 * RADIUS / (1 + (1 - 4 * RADIUS**2).sqrt()) < rho
    # Row and column sum bounds for the tail of the normalized pencil minus I.
    max_sum = (1 + rho*rho + 1 + rho*rho) * rho**(2*DEPTH + 1) / (1 - rho*rho)**2
    assert max_sum < arb(1) / 2


def determinant(x):
    """Enclose the finite Schur determinant, including the exact infinite tail."""
    s, q, c = pencil(x)
    older, last = acb(1), (1 - q - s) / c
    edge = s*q / c  # Edge (j-1,j) for j=1.
    for _ in range(1, DEPTH):
        diagonal = 1 - (1 + q) * edge
        older, last = last, diagonal * last - edge**2 * older
        edge *= q
    # The normalized tail has inverse norm <2. Only its (0,0) entry
    # enters the correction; use a square containing the complex disk.
    tail_entry = acb(arb(0, 2), arb(0, 2))
    return last - edge**2 * older * tail_entry


def real_sign(x):
    value = determinant(acb(x)).real
    if value > 0:
        return 1
    if value < 0:
        return -1
    raise ArithmeticError("Interval did not certify the requested sign")


def angle_value(turns):
    angle = 2 * arb.pi() * turns
    return determinant(RADIUS * acb(angle.cos(), angle.sin()))


def certified_winding():
    # Parameterize angles in turns, with dyadic endpoints and midpoints.
    visits = 0
    def increment(left, right, start_value, end_value, depth):
        nonlocal visits
        middle = (left + right) / 2
        arc = angle_value(arb(middle, (right - left) / 2))
        if arc.real > 0 or arc.real < 0 or arc.imag > 0 or arc.imag < 0:
            # The entire image stays in this open half-plane, so the true
            # argument increment is the principal argument of the endpoint ratio.
            ratio = end_value / start_value
            if ratio.real > 0 or ratio.imag > 0 or ratio.imag < 0:
                visits += 1
                return ratio.arg()
        if depth >= 24:
            raise ArithmeticError("Subdivision limit reached")
        mid_value = angle_value(middle)
        return (increment(left, middle, start_value, mid_value, depth + 1)
                + increment(middle, right, mid_value, end_value, depth + 1))

    # Start from a modest grid so broad input boxes do not cross a square-root cut.
    total = arb(0)
    grid = 128
    start_value = angle_value(arb(0))
    for j in range(grid):
        left, right = arb(j) / grid, arb(j + 1) / grid
        end_value = angle_value(right)
        total += increment(left, right, start_value, end_value, 0)
        start_value = end_value
    count = total / (2 * arb.pi())
    assert count > arb(3)/2 and count < arb(5)/2
    print(f"Winding enclosure {count}, certified arcs {visits}")


def main():
    check_tail()
    values = [arb(n) / 100000 for n in (42585, 42586, 46552, 46553)]
    signs = [real_sign(x) for x in values]
    assert signs == [1, -1, -1, 1], signs
    print("Real endpoint signs:", signs)
    certified_winding()


if __name__ == "__main__":
    main()
