"""Numeric sanity check that the 'implied' constraints really follow from {|K|=103, every plane <= 22, 0<=x<=1} (LP level):
 (1) max of a line sum is 29/5 = 5.8 (so integer <= 5);
 (2) with K∩H = S fixed (m=8 class 0), the min of a plane sum through a cap-line of S is exactly 22."""
import json, numpy as np
from scipy.optimize import linprog
from pg import PG
g = PG(4); L = g.lines()
A = g.inc.astype(float); b = np.full(g.n, 22.0)
row = np.zeros(g.n); row[list(L[0])] = 1
r = linprog(-row, A_ub=A, b_ub=b, A_eq=[np.ones(g.n)], b_eq=[103.0], bounds=[(0, 1)] * g.n, method="highs")
print("max line sum (LP):", round(-r.fun, 6))
cls = json.load(open("classes_m8.json"))["classes"][0]
S = {g.index[(0, *p)] for p in cls["points"]}
Hidx = g.index[(1, 0, 0, 0)]
bounds = [((1, 1) if p in S else (0, 0)) if g.inc[Hidx, p] else (0, 1) for p in range(g.n)]
mask = np.arange(g.n) != Hidx
vals = []
for h in range(g.n):
    if h != Hidx and sum(g.inc[h, p] for p in S) == 3:
        r = linprog(A[h], A_ub=A[mask], b_ub=b[mask], A_eq=[np.ones(g.n)], b_eq=[103.0], bounds=bounds, method="highs")
        vals.append(round(r.fun, 6))
print("min plane sum through a 3-line of S (LP), over", len(vals), "planes:", sorted(set(vals)))
