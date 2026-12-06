# -*- coding: utf-8 -*-
"""Exact tests for slab colourings of a unit-direction set:
 (a) exhaustive over t in (Z/N)^rank ; (b) MILP (HiGHS) over real t."""
import sys, time, itertools
import numpy as np
from usq import *
from slab import *
from units import *

def exhaustive(C, PA, PB, N, chunk=1 << 20):
    n = C.shape[1]
    total = N ** n
    best = 10**9; nsol = 0; sol = None
    # fix nothing; iterate in chunks
    for start in range(0, total, chunk):
        idx = np.arange(start, min(total, start + chunk), dtype=np.int64)
        T = np.empty((len(idx), n), dtype=np.int16)
        x = idx.copy()
        for j in range(n):
            T[:, j] = x % N; x //= N
        val = (T.astype(np.int32) @ C.T.astype(np.int32)) % N
        m = np.minimum(val, N - val)
        ok = np.ones(len(idx), bool)
        for a, b in zip(PA, PB):
            ok &= (2 * (m[:, a] + m[:, b]) >= N)
            if not ok.any(): break
        c = int(ok.sum())
        if c and sol is None: sol = T[np.nonzero(ok)[0][0]].tolist()
        nsol += c
    return nsol, sol

def milp_slab(C, PA, PB, time_limit=600):
    from scipy.optimize import milp, LinearConstraint, Bounds
    nu, n = C.shape
    # variables: t (n) in [0,1], k_u int, s_u in [-1/2,1/2], z_u binary, m_u in [0,1/2]
    nv = n + 4 * nu
    it = lambda j: j; ik = lambda u: n + u; isv = lambda u: n + nu + u; iz = lambda u: n + 2 * nu + u; im = lambda u: n + 3 * nu + u
    A = []; lo = []; hi = []
    for u in range(nu):
        r = np.zeros(nv); r[:n] = C[u]; r[ik(u)] = -1; r[isv(u)] = -1; A.append(r); lo.append(0); hi.append(0)   # C t - k - s = 0
        r = np.zeros(nv); r[im(u)] = 1; r[isv(u)] = -1; r[iz(u)] = 1; A.append(r); lo.append(-np.inf); hi.append(1)   # m <= s + (1-z)
        r = np.zeros(nv); r[im(u)] = 1; r[isv(u)] = 1; r[iz(u)] = -1; A.append(r); lo.append(-np.inf); hi.append(0)   # m <= -s + z
    for a, b in zip(PA, PB):
        r = np.zeros(nv); r[im(a)] = 1; r[im(b)] = 1; A.append(r); lo.append(0.5); hi.append(np.inf)
    lb = np.zeros(nv); ub = np.ones(nv)
    L1 = np.abs(C).sum(1)
    for u in range(nu):
        lb[ik(u)] = -L1[u] - 1; ub[ik(u)] = L1[u] + 1
        lb[isv(u)] = -0.5; ub[isv(u)] = 0.5; ub[im(u)] = 0.5
    integ = np.zeros(nv); integ[n:n + nu] = 1; integ[n + 2 * nu:n + 3 * nu] = 1
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(np.array(A), lo, hi), bounds=Bounds(lb, ub), integrality=integ,
               options={'time_limit': time_limit})
    return res

if __name__ == '__main__':
    f = sys.argv[1]; mode = sys.argv[2]
    Vd = np.load(f)
    Vd, I, J = orth_pairs(np.concatenate([Vd, -Vd]))
    found, (C, PA, PB, used) = analyse_units(f, Vd, I, J, Ns=(2,), restarts=1, log=None)
    print('rank', C.shape[1], 'dirs', C.shape[0], 'pairs', len(PA))
    if mode == 'ex':
        for N in [int(x) for x in sys.argv[3].split(',')]:
            t0 = time.time(); ns, sol = exhaustive(C, PA, PB, N)
            line = '%s exhaustive Z/%d^%d: %d slab colourings (%.0fs) %s' % (f, N, C.shape[1], ns, time.time() - t0, sol if sol else '')
            print(line, flush=True); open('slab.log', 'a').write(line + '\n')
    else:
        t0 = time.time(); res = milp_slab(C, PA, PB, time_limit=int(sys.argv[3]))
        line = '%s MILP real slab feasibility: status=%d (%s) %.0fs' % (f, res.status, res.message, time.time() - t0)
        if res.x is not None: line += ' t=' + str(np.round(res.x[:C.shape[1]], 4).tolist())
        print(line, flush=True); open('slab.log', 'a').write(line + '\n')
