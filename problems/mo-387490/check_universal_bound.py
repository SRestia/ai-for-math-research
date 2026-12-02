"""Bound the explicit one-dimensional integral in the median comparison."""
import math
from pathlib import Path
import sys

from scipy.optimize import minimize_scalar

local_flint = Path(__file__).resolve().parents[2] / '.oma' / 'flint-lib'
if local_flint.exists():
    sys.path.insert(0, str(local_flint))
from flint import arb, ctx


def main():
    ctx.prec=100
    steps=40
    cutoff=16
    total=arb(-cutoff).exp()
    for i in range(steps*cutoff):
        t=(i+0.5)/steps
        def objective(a):
            return math.exp(-a*t)*(1/(1-a)-math.expm1(-a)/a)/2
        res=minimize_scalar(objective,bounds=(1e-9,1-1e-9),method='bounded')
        numerator=round(res.x*10**6) if res.fun<1 else 0
        a=arb(numerator)/10**6
        assert 0<=a<1
        coeff=arb(1) if numerator==0 else (1/(1-a)-(-a).expm1()/a)/2
        left=arb(i)/steps; right=arb(i+1)/steps
        total+=coeff*((-(1+a)*left).exp()-(-(1+a)*right).exp())/(1+a)
    print('Universal upper bound:',total)
    assert total<arb(81)/100


if __name__=='__main__':
    main()
