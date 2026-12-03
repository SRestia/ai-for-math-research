"""Check a positive order-five bimagic square over the real quadratic field Q(sqrt(880193))."""
from math import isqrt


RADICAND = 880193
SHIFT = 10**12
A = (
    (211173076960, 65996739031, 29234543281, -450247952890, 143843593618),
    (-456569499016, 143843593618, 120915446161, 19419511138, 172390948099),
    (92217633589, 29234543281, -450379926928, 208012303897, 120915446161),
    (77235043255, 211173076960, 92217633589, 75943745212, -456569499016),
    (75943745212, -450247952890, 208012303897, 146872392643, 19419511138),
)
B = (
    (17653755, 0, -45410190, 10761030, 16995405),
    (3160080, -16995405, 35654640, -21819315, 0),
    (-43291500, 45410190, 0, 33535950, -35654640),
    (0, -17653755, 43291500, -22477665, -3160080),
    (22477665, -10761030, -33535950, 0, 21819315),
)


def main():
    assert isqrt(RADICAND)**2 != RADICAND
    rows = [[(SHIFT+a,b) for a,b in zip(ar,br)] for ar,br in zip(A,B)]
    entries = {v for row in rows for v in row}
    assert len(entries) == 25
    assert all(a>(isqrt(RADICAND)+1)*abs(b) for a,b in entries)
    # Independent rational-coordinate differences rule out rationalizing by one affine transform.
    a,b = rows[0][1]
    differences = [(c-a,d-b) for c,d in entries]
    assert any(x*v-y*u for x,y in differences for u,v in differences)
    lines = rows + list(zip(*rows)) + [[rows[i][i] for i in range(5)],
                                      [rows[i][4-i] for i in range(5)]]
    for line in lines:
        assert sum(a for a,b in line) == 5*SHIFT
        assert sum(b for a,b in line) == 0
        assert sum(a*a+RADICAND*b*b for a,b in line) == 5*SHIFT**2+275664009152718365320196
        assert sum(a*b for a,b in line) == 0
    print("25 positive, distinct algebraic integers. All 12 lines have identical sums and square sums.")


if __name__ == "__main__":
    main()
