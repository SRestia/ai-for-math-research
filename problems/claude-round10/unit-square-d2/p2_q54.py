# structure of the periodic colourings of the dead module Q(sqrt5) den 4 on M/2M (64 classes): count them, algebraic degree.
import numpy as np, itertools, sys
from pysat.solvers import Solver
from p2_common import load
uf = sys.argv[1]; N = int(sys.argv[2])
V, B, C, PA, PB = load(uf); n = C.shape[1]; tot = N ** n
idx = np.arange(tot); X = np.stack([(idx // N ** j) % N for j in range(n)], 1); w = N ** np.arange(n)
cl = set()
for a, b in zip(PA, PB):
    for sa in (1, -1):
        for sb in (1, -1):
            A = sa * C[a]; Bv = sb * C[b]
            e = np.stack([idx, ((X + A) % N) @ w, ((X + Bv) % N) @ w, ((X + A + Bv) % N) @ w], 1)
            for row in e.tolist(): cl.add(tuple(sorted(set(row))))
print(uf, 'M/%dM: %d classes, %d distinct constraints, sizes %s' % (N, tot, len(cl), sorted(set(len(c) for c in cl))))
S = Solver(name='cadical153', bootstrap_with=[[v + 1 for v in c] for c in cl] + [[-v - 1 for v in c] for c in cl] + [[1]])
sols = []
while S.solve() and len(sols) < 5000:
    m = S.get_model(); sols.append(np.array([1 if x > 0 else 0 for x in m[:tot]])); S.add_clause([-x for x in m[:tot]])
print('colourings with c(0)=1:', len(sols), '(capped at 5000)')
if sols and N == 2:
    # algebraic normal form over F_2 (Moebius transform), degree
    degs = {}
    for s in sols:
        f = s.copy()
        for j in range(n):
            for i in range(tot):
                if (i >> j) & 1: f[i] ^= f[i ^ (1 << j)]
        d = max(bin(i).count('1') for i in range(tot) if f[i])
        degs[d] = degs.get(d, 0) + 1
    print('algebraic degree of the colourings as Boolean functions on F_2^6:', degs, ' balance (number of 1s):', sorted(set(int(s.sum()) for s in sols)))
