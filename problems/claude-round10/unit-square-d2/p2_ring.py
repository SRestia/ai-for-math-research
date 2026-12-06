# -*- coding: utf-8 -*-
"""Linear-type colourings through ring homomorphisms to F_p for larger p:
c(x) = chi(lam . pi(x)),  pi : Z[1/24][sqrt m] -> F_p (sqrt m -> r), lam in P^2(F_p), chi ARBITRARY on F_p (SAT on p variables).
Prefilter: lam.u != 0 for every unit direction u of the module (otherwise chi would have to alternate along an odd cycle).
Usage: python p2_ring.py <units file> p1,p2,..."""
import sys, time, numpy as np
from pysat.solvers import Solver
from p2_common import load
uf = sys.argv[1]; V, B, C, PA, PB = load(uf)
m = {'Q2': 2, 'Q3': 3, 'Q5': 5, 'Q6': 6}[uf.split('_')[1]]
log = open('p2_ring.log', 'a', encoding='utf-8')
for p in [int(x) for x in sys.argv[2].split(',')]:
    roots = [r for r in range(p) if (r * r - m) % p == 0]
    if not roots: print('%s p=%d inert' % (uf, p)); continue
    inv24 = pow(24, -1, p); t0 = time.time(); tested = 0; passed = 0; found = []
    lams = [(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)]
    L = np.array(lams, dtype=np.int64)
    for r in roots:
        U = ((V[:, :, 0] + V[:, :, 1] * r) * inv24) % p
        A = (L @ U.T) % p                                  # (nlam, ndir)
        ok = (A != 0).all(1)
        tested += len(L); passed += int(ok.sum())
        for i in np.nonzero(ok)[0]:
            a = A[i, PA]; b = A[i, PB]
            ab = set(zip(a.tolist(), b.tolist())) | set(zip(a.tolist(), ((-b) % p).tolist()))
            edges = set(frozenset((x, (x + s) % p, (x + t) % p, (x + s + t) % p)) for s, t in ab for x in range(p))
            cl = [[v + 1 for v in e] for e in edges] + [[-v - 1 for v in e] for e in edges]
            S = Solver(name='cadical153', bootstrap_with=cl); res = S.solve(); mod = S.get_model() if res else None; S.delete()
            if res: found.append((r, lams[i], [x for x in range(p) if mod[x] > 0]))
    line = '%s p=%d (roots %s): %d lam tested, %d pass the prefilter, %d admit a colouring %s  %.0fs' % (uf, p, roots, tested, passed, len(found), found[:2], time.time() - t0)
    print(line, flush=True); log.write(time.strftime('%H:%M:%S ') + line + '\n'); log.flush()
