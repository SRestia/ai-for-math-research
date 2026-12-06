# -*- coding: utf-8 -*-
"""Invariant-based colouring search.  Choose a map I : M -> finite set and ask (SAT) for a colouring of a window that
depends only on I(x).  Invariants: 'rad N'  = D^2|x|^2 = S1 + S2*sqrt(m) reduced mod N  (radial / quadratic colourings),
'lin k' = x mod kM, and products.  A solution on a large window with few classes is a candidate colouring of the whole module.
Usage: python p2_inv.py <units> <field> <den> <R> spec1 spec2 ...   spec = e.g. rad8, lin2, rad8+lin2"""
import sys, time, numpy as np
from usq import *
from slab import hnf_basis
from units import FIELDS
from lattice import ambient_ball, in_module, squares_by_type, load_units
from p2_common import load
from pysat.solvers import Solver
f, fld, D, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
Vd, I, J = load_units(f)
basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in np.unique(np.concatenate([I, J]))])
A = ambient_ball(FIELDS[fld], D, R); P = A[in_module(basis, A)]
sq = squares_by_type(P, Vd, I, J)
col = FIELDS[fld][1]; m = int(round(BASISVAL[col] ** 2)); sc = DEN // D
a = P[:, :, 0] // sc; b = P[:, :, col] // sc
S1 = (a * a + m * b * b).sum(1); S2 = 2 * (a * b).sum(1)
V_, B_, C_, PA_, PB_ = load(f)
co = np.rint(np.stack([P[:, :, 0], P[:, :, col]], axis=2).reshape(len(P), 6) @ np.linalg.inv(B_.astype(float))).astype(np.int64)
assert (co @ B_ == np.stack([P[:, :, 0], P[:, :, col]], axis=2).reshape(len(P), 6)).all()
log = open('p2_inv.log', 'a', encoding='utf-8')
print('%s window Q<=%.3f: %d points, %d squares' % (f, R, len(P), len(sq)), flush=True)
for spec in sys.argv[5:]:
    parts = []
    for s in spec.split('+'):
        if s.startswith('rad'): N = int(s[3:]); parts += [S1 % N, S2 % N]
        elif s.startswith('lin'): k = int(s[3:]); parts += [co[:, j] % k for j in range(6)]
    keyarr = np.stack(parts, 1)
    uniq, cls = np.unique(keyarr, axis=0, return_inverse=True); cls = cls.ravel()
    E = np.sort(cls[sq], axis=1)
    cl = set(tuple(sorted(set(r))) for r in E.tolist())
    t0 = time.time()
    if any(len(c) == 1 for c in cl): res = 'UNSAT (a square inside one class)'
    else:
        S = Solver(name='cadical153', bootstrap_with=[[v + 1 for v in c] for c in cl] + [[-v - 1 for v in c] for c in cl])
        r = S.solve(); res = 'SAT' if r else 'UNSAT'
        if r:
            mod = S.get_model(); chi = np.array([1 if x > 0 else 0 for x in mod[:len(uniq)]])
            np.savez('p2_inv_%s_%s_%.3f.npz' % (f.replace('.npy', ''), spec, R), uniq=uniq, chi=chi)
    line = '%s Q<=%.3f invariant %-14s: %6d classes, %7d distinct constraints: %s  %.0fs' % (f, R, spec, len(uniq), len(cl), res, time.time() - t0)
    print(line, flush=True); log.write(time.strftime('%H:%M:%S ') + line + '\n'); log.flush()
