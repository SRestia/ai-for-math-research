# -*- coding: utf-8 -*-
"""Count ALL colourings of F_p^3 without monochromatic unit square (SAT enumeration with blocking clauses) and compare
with the algebraic family chi(lam.x), lam isotropic.  Usage: python p2_ff_count.py p cap"""
import sys, itertools, numpy as np
from pysat.solvers import Solver
from p2_ff import orth_pairs
p = int(sys.argv[1]); cap = int(sys.argv[2])
U, OP = orth_pairs(p); n = p ** 3
pts = list(itertools.product(range(p), repeat=3)); idx = {x: i for i, x in enumerate(pts)}
add = lambda x, u: tuple((a + b) % p for a, b in zip(x, u))
edges = set(frozenset((idx[x], idx[add(x, u)], idx[add(x, v)], idx[add(add(x, u), v)])) for u, v in OP for x in pts)
S = Solver(name='cadical153', bootstrap_with=[[v + 1 for v in e] for e in edges] + [[-v - 1 for v in e] for e in edges])
sols = []
while len(sols) < cap and S.solve():
    m = S.get_model(); sols.append(tuple(1 if x > 0 else 0 for x in m[:n])); S.add_clause([-x for x in m[:n]])
print('F_%d^3: %d colourings found%s' % (p, len(sols), ' (cap reached)' if len(sols) >= cap else ' (complete enumeration)'))
# algebraic family
alg = set()
for lam in itertools.product(range(p), repeat=3):
    if lam == (0, 0, 0) or sum(l * l for l in lam) % p: continue
    vals = [sum(l * t for l, t in zip(lam, x)) % p for x in pts]
    ab = set((sum(l * t for l, t in zip(lam, u)) % p, sum(l * t for l, t in zip(lam, v)) % p) for u, v in OP)
    for chi in range(1, (1 << p) - 1):
        ok = True
        for a, b in ab:
            for t in range(p):
                k = ((chi >> t) & 1) + ((chi >> ((t + a) % p)) & 1) + ((chi >> ((t + b) % p)) & 1) + ((chi >> ((t + a + b) % p)) & 1)
                if k == 0 or k == 4: ok = False; break
            if not ok: break
        if ok: alg.add(tuple((chi >> v) & 1 for v in vals))
print('algebraic colourings chi(lam.x), lam isotropic: %d distinct; all found colourings algebraic: %s; all algebraic found: %s' % (
    len(alg), all(s in alg for s in sols), alg <= set(sols)))
print('red-class sizes among found colourings:', sorted(set(sum(s) for s in sols)))
