# -*- coding: utf-8 -*-
"""A candidate suggested by the sieve: Q(sqrt2) with 7 in the denominator.  All unit vectors of (1/D) Z[sqrt2]^3
(standalone exact enumeration, integers only), module M_D spanned by them, then the cheap sieves:
cyclic quotients Z/N with arbitrary chi, ring homs to F_p (linear type), numeric slab margin.
Usage: python p2_q2den.py D"""
import sys, time, itertools, math, numpy as np
from slab import hnf_basis, coords
from p2_common import lll
from p2_multi import cyc_search, good_table
D = int(sys.argv[1]); s2 = math.sqrt(2); t0 = time.time()
els = [(a, b) for a in range(-D, D + 1) for b in range(-int(D / s2) - 1, int(D / s2) + 2) if abs(a + b * s2) <= D + 1e-9 and abs(a - b * s2) <= D + 1e-9]
sq = {}
for (a, b) in els: sq.setdefault((a * a + 2 * b * b, 2 * a * b), []).append((a, b))
units = set()
for i, x in enumerate(els):
    sx = (x[0] * x[0] + 2 * x[1] * x[1], 2 * x[0] * x[1])
    for y in els[i:]:
        r = (D * D - sx[0] - y[0] * y[0] - 2 * y[1] * y[1], -sx[1] - 2 * y[0] * y[1])
        for z in sq.get(r, ()):
            for perm in itertools.permutations((x, y, z)): units.add(perm)
U = np.array(sorted(units), dtype=np.int64)                       # (n,3,2): coordinate = (a + b sqrt2)/D
flat = U.reshape(len(U), 6)
first = np.array([row[np.nonzero(row)[0][0]] for row in flat]); Vd = U[first > 0]
f = Vd[:, :, 0] + s2 * Vd[:, :, 1]; G = f @ f.T
I, J = np.nonzero(np.triu(np.abs(G) < 1e-6, 1))
def dot(u, v):
    return ((u[:, :, 0] * v[:, :, 0] + 2 * u[:, :, 1] * v[:, :, 1]).sum(1), (u[:, :, 0] * v[:, :, 1] + u[:, :, 1] * v[:, :, 0]).sum(1))
d0, d1 = dot(Vd[I], Vd[J]); ok = (d0 == 0) & (d1 == 0); I, J = I[ok], J[ok]
used = np.unique(np.concatenate([I, J]))
print('Q(sqrt2) D=%d: %d unit vectors, %d directions, %d orthogonal pairs (%d directions in pairs)  %.0fs' % (D, len(U), len(Vd), len(I), len(used), time.time() - t0), flush=True)
rows = [Vd[u].reshape(-1).tolist() for u in used]
hb = hnf_basis(rows); B0 = np.array([p for c, p in hb], dtype=np.int64)
emb = lambda r: np.concatenate([(r.reshape(3, 2)[:, 0] + s2 * r.reshape(3, 2)[:, 1]) / D, (r.reshape(3, 2)[:, 0] - s2 * r.reshape(3, 2)[:, 1]) / D])
B = lll(B0, emb)
C = np.rint(Vd[used].reshape(len(used), 6) @ np.linalg.inv(B.astype(float))).astype(np.int64)
assert (C @ B == Vd[used].reshape(len(used), 6)).all()
remap = -np.ones(len(Vd), int); remap[used] = np.arange(len(used)); PA = remap[I]; PB = remap[J]
print('rank %d, max |coefficient| %d, max L1 %d' % (C.shape[1], np.abs(C).max(), np.abs(C).sum(1).max()), flush=True)
np.savez('p2_M_Q2_den%d.npz' % D, V=Vd[used], B=B, C=C, PA=PA, PB=PB)
log = open('p2_q2den.log', 'a', encoding='utf-8')
def say(s):
    print(s, flush=True); log.write(time.strftime('%H:%M:%S ') + ('D=%d: ' % D) + s + '\n'); log.flush()
say('%d directions in %d orthogonal pairs' % (len(used), len(I)))
for N in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13):
    t1 = time.time(); nsol, firstidx, best = cyc_search(C, PA, PB, N, good_table(N), 0, 1)
    say('cyclic quotient Z/%d with arbitrary chi: %d of %d homs work (%.0fs)' % (N, nsol, N ** 6, time.time() - t1))
# ring homs to F_p, linear type
from pysat.solvers import Solver
for p in (17, 23, 31, 41, 47, 71, 73, 79):
    if D % p == 0: continue
    roots = [r for r in range(p) if (r * r - 2) % p == 0]; invD = pow(D, -1, p)
    L = np.array([(1, y, z) for y in range(p) for z in range(p)] + [(0, 1, z) for z in range(p)] + [(0, 0, 1)], dtype=np.int64)
    npass = 0; nfound = 0
    for r in roots:
        Up = ((Vd[used][:, :, 0] + Vd[used][:, :, 1] * r) * invD) % p
        A = (L @ Up.T) % p; okl = (A != 0).all(1); npass += int(okl.sum())
        for i in np.nonzero(okl)[0]:
            a = A[i, PA]; b = A[i, PB]
            ab = set(zip(a.tolist(), b.tolist())) | set(zip(a.tolist(), ((-b) % p).tolist()))
            edges = set(frozenset((x, (x + s) % p, (x + t) % p, (x + s + t) % p)) for s, t in ab for x in range(p))
            S = Solver(name='cadical153', bootstrap_with=[[v + 1 for v in e] for e in edges] + [[-v - 1 for v in e] for e in edges]); nfound += bool(S.solve()); S.delete()
    say('ring hom to F_%d (roots %s), linear type: %d lam pass the prefilter, %d admit a colouring' % (p, roots, npass, nfound))
rng = np.random.default_rng(0)
def F(T):
    x = T @ C.T; d = np.abs(x - np.rint(x)); return (d[:, PA] + d[:, PB]).min(1)
T = rng.random((100000, 6)); v = F(T); bestT = T[np.argsort(-v)[:20]].copy(); bv = F(bestT)
for step in (0.03, 0.01, 0.003, 0.001, 0.0003):
    for it in range(200):
        cand = bestT + rng.normal(0, step, bestT.shape); cv = F(cand); mk = cv > bv; bestT[mk] = cand[mk]; bv[mk] = cv[mk]
say('numeric slab margin: best min ||l(u)||+||l(v)|| = %.4f (needs 0.5)' % bv.max())
