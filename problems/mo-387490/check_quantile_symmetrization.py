"""Interval certificate for a counterexample to a proposed auxiliary comparison.

X has unnormalized density exp(x/l) for x<0, 1 for 0<=x<=1, with l=3/40.
Y has quantile (Q(p)-Q(1-p))/2. At no point is b_X compared to Laplace.
Requires python-flint and NumPy. All final inequalities are Arb ball operations.
"""
import math
from pathlib import Path
import sys

import numpy as np

local_flint = Path(__file__).resolve().parents[2] / '.oma' / 'flint-lib'
if local_flint.exists():
    sys.path.insert(0, str(local_flint))
from flint import arb, ctx


ctx.prec = 140
ell = arb(3) / 40
alpha = ell / (1 + ell)
size = 16384
rounding = 10**10


def qx(p):
    if p < alpha:
        return ell * (p / alpha).log()
    return (1+ell)*p - ell


def mgf_x(c):
    if c == 0:
        return arb(1), (arb(1)/2 - ell**2)/(1+ell)
    ec = c.exp()
    m = ell/(1+ell*c) + (ec-1)/c
    dm = -ell**2/(1+ell*c)**2 + ((c-1)*ec+1)/c**2
    return m/(1+ell), dm/m


def x_tilt(x):
    # Locate a *proposed* bracket. The calling code verifies both endpoints.
    l = 3/40
    lo, hi = -1/l+1e-10, 2*size
    for _ in range(70):
        c=(lo+hi)/2
        if c>50:
            expect=1-1/c
        elif abs(c)<1e-4:
            j = 1+c/2+c*c/6+c**3/24
            dj = 1/2+c/3+c*c/8+c**3/30
            expect=(-l*l/(1+l*c)**2+dj)/(l/(1+l*c)+j)
        else:
            ec=math.exp(c)
            expect=(-l*l/(1+l*c)**2+((c-1)*ec+1)/c**2)/(l/(1+l*c)+math.expm1(c)/c)
        if expect<x:
            lo=c
        else:
            hi=c
    return (lo+hi)/2


def certify_lower_x():
    total=arb(0)
    for j in range(1,size):
        x=qx(arb(j)/size)
        proposed=x_tilt(float(x))
        middle=arb(round(proposed*rounding))/rounding
        delta=arb(1)/10**6*(1+abs(middle))
        left, right=middle-delta, middle+delta
        assert 1+ell*left>0
        assert mgf_x(left)[1]<x<mgf_x(right)[1]
        value, mean=mgf_x(middle)
        # At the minimizer c*, convexity bounds log M(c*)-c*x from below
        # by its supporting line at middle, and |c*-middle| <= delta.
        total += value*(-middle*x-abs(mean-x)*delta).exp()
    # phi(Q(p)) is unimodal with maximum <=1. On each grid interval its
    # infimum is at an endpoint. Summing minima loses at most one unit.
    return (total-1)/size


def half_mgf_y(c):
    # Integral of exp(c*(Q(1-q)-Q(q))/2) over 0<q<1/2.
    if c==0:
        return arb(1)/2
    a=c*ell/2
    assert abs(a)<1
    term=arb(1); series=arb(0); terms=24
    for j in range(terms):
        series+=term/(1-a+j)
        term*=(-a)/(j+1)
    # For j>=terms, 1-a+j>=1, |a|<=1 and sum(1/j!)<=2/terms!.
    series+=arb(0,1)*2/math.factorial(terms)
    return alpha*(c/2).exp()*series + (c*(1-ell)/2).expm1()/(c*(1+ell))


def y_tilts():
    # Floating-point interpolation only proposes tilts. Every admissible tilt
    # gives an upper bound, so no interpolation error enters the certificate.
    l=3/40
    grid=np.linspace(0,2/l-1e-4,10001)
    def half(grid):
        a=grid*l/2
        term=np.ones_like(grid); series=np.zeros_like(grid)
        for j in range(24):
            series+=term/(1-a+j)
            term*=-a/(j+1)
        with np.errstate(invalid='ignore'):
            middle=np.expm1(grid*(1-l)/2)/(grid*(1+l))
        middle[grid==0]=(1-l)/(2*(1+l))
        return l/(1+l)*np.exp(grid/2)*series+middle
    logm=np.log(half(grid)+half(-grid))
    deriv=np.gradient(logm,grid); deriv[0]=0
    return deriv,grid


def certify_upper_y():
    total=arb(1); deriv,grid=y_tilts()
    for j in range(1,size//2):
        q=arb(j)/size
        x=(qx(1-q)-qx(q))/2
        suggested=np.interp(float(x),deriv,grid)
        c=arb(round(suggested*rounding))/rounding
        total+=(half_mgf_y(c)+half_mgf_y(-c))*(-c*x).exp()
    # On this half of the quantile interval phi is increasing towards the
    # median, so the right endpoints bound the integral from above.
    return 2*total/size


if __name__=='__main__':
    lower=certify_lower_x(); upper=certify_upper_y()
    print('lower bound for b_X:',lower)
    print('upper bound for b_Y:',upper)
    print('certified lower bound for b_X-b_Y:',lower-upper)
    assert lower>upper
