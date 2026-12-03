"""Generate a Boyer 4b witness from three cube pairs and one elliptic point.

Arguments are a1 d1 a2 d2 a3 d3 x y as positive or signed rational numbers.
The pairs must already be oriented so rho and the tangent-fiber sum N are positive.
The input point x,y may be anywhere on the affine fiber, including a signed branch.
"""

from fractions import Fraction as Q
from itertools import count
from math import gcd, lcm
import sys

def add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y = P
    u,v = Q
    if x == u and y == -v:
        return None
    slope = 3*x*x/(2*y) if P==Q else (y-v)/(x-u)
    w = slope*slope-x-u
    return w,slope*(x-w)-y


def check_lines(grid):
    sums = [sum(row) for row in grid]+[sum(col) for col in zip(*grid)]
    sums += [sum(grid[i][i] for i in range(6)),sum(grid[i][5-i] for i in range(6))]
    assert len(set(sums))==1
    return sums[0]


def layout(a,d,b,c):
    rows = [[None]*6 for _ in range(6)]
    for i in range(3):
        for j in range(3):
            k = (-j-i)%3
            rows[i][j],rows[i][5-j] = a[i]*b[k],d[i]*c[k]
            rows[5-i][j],rows[5-i][5-j] = d[i]*b[k],a[i]*c[k]
    return rows


def multipliers(rho,x,y):
    shift = -(x**3-y**3)/(6*(1-rho*rho))
    return (1+shift,rho-shift,x),(1-shift,rho+shift,y)


def construct(pairs,x,y):
    a,d = zip(*pairs)
    original = tuple(a)+tuple(d)
    assert min(original)>0 and len(set(original))==6
    common = a[0]**3+d[0]**3
    assert all(v**3+w**3==common for v,w in pairs)
    ds = [v**3-w**3 for v,w in pairs]
    rho = -ds[0]/ds[1]
    n = -2*ds[0]*(1-rho*rho)/ds[2]
    assert rho>0 and n>0 and n==x**3+y**3
    p = 12*n/(x+y),36*n*(x-y)/(x+y)
    assert p[1]**2==p[0]**3-432*n*n
    multiple = None
    for m in count(1):
        multiple = add(multiple,p)
        if multiple is None:
            raise ValueError("The input point has finite order and supplied no square.")
        X,Y = multiple
        x1,y1 = (36*n+Y)/(6*X),(36*n-Y)/(6*X)
        b,c = multipliers(rho,x1,y1)
        if min(*b,*c)<=0:
            continue
        grid = layout(a,d,b,c)
        entries = [v for line in grid for v in line]
        if len(set(entries))!=36:
            continue
        scale = lcm(*(v.denominator for v in entries))
        roots = [[int(v*scale) for v in line] for line in grid]
        g = gcd(*(v for line in roots for v in line))
        roots = [[v//g for v in line] for line in roots]
        cubes = [[v**3 for v in line] for line in roots]
        return m,roots,check_lines(cubes)


def test():
    # A rational identity test in cube-value coordinates. These six input
    # values are not asserted to be cubes and this fixture is not a solution.
    spans = [Q(-1),Q(2),Q(4,3)]
    common = 10
    a,d = [(tuple((common+sign*s)/2 for s in spans)) for sign in (1,-1)]
    x,y = Q(1),Q(1,2)
    rho = -spans[0]/spans[1]
    b,c = multipliers(rho,x,y)
    b,c = [v**3 for v in b],[v**3 for v in c]
    assert sum(b)==sum(c)
    assert check_lines(layout(a,d,b,c))==common*sum(b)
    print("Checked both tangent equations and all 14 line sums in cube-value coordinates.")


if __name__=="__main__":
    if hasattr(sys,"set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    if len(sys.argv)==1:
        test()
    elif len(sys.argv)==9:
        values = list(map(Q,sys.argv[1:]))
        k,roots,total = construct(list(zip(values[:6:2],values[1:6:2])),*values[6:])
        print("multiple",k,"magic sum",total)
        for line in roots:
            print(*line)
    else:
        raise SystemExit(__doc__)
