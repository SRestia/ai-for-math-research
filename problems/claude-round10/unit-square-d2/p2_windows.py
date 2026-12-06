# -*- coding: utf-8 -*-
"""C3: window shapes for the module of units_Q5_8 (or another units file): points / squares / ratio.
 ball     : |x|^2 + |sx|^2 <= 2R          (s = Galois conjugation; the phase-1 window)
 ellipsoid: w|x|^2 + (2-w)|sx|^2 <= 2R
 product  : |x|^2 <= r1 and |sx|^2 <= r2   (cut-and-project window)
 cubeprod : max-norm versions
 zonotope : { sum n_i u_i : 0 <= n_i <= m } over a few orthonormal frames of unit vectors (translated copy of a box image)"""
import sys, time, itertools, numpy as np
from usq import *
from slab import hnf_basis
from units import FIELDS
from lattice import ambient_ball, in_module, squares_by_type, load_units

f, fld, D = sys.argv[1], sys.argv[2], int(sys.argv[3]); Rbig = float(sys.argv[4])
Vd, I, J = load_units(f)
basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in np.unique(np.concatenate([I, J]))])
A = ambient_ball(FIELDS[fld], D, Rbig); P = A[in_module(basis, A)]
col = FIELDS[fld][1]; s = float(BASISVAL[col])
X = (P[:, :, 0] + s * P[:, :, col]) / DEN; Y = (P[:, :, 0] - s * P[:, :, col]) / DEN
nx = (X * X).sum(1); ny = (Y * Y).sum(1)
out = open('p2_windows.log', 'a', encoding='utf-8')
def report(name, mask):
    Q = P[mask]
    if len(Q) < 50 or len(Q) > 40000: return
    sq = squares_by_type(Q, Vd, I, J)
    line = '%s %-46s points %6d squares %7d ratio %.2f' % (f, name, len(Q), len(sq), len(sq) / len(Q))
    print(line, flush=True); out.write(line + '\n'); out.flush()
print('ambient module points with Q <= %.2f: %d' % (Rbig, len(P)))
for R in (1.25, 1.5, 2.0):
    report('ball Q<=%.3f' % R, nx + ny <= 2 * R + 1e-9)
for w in (0.6, 0.8, 1.2, 1.4):
    for R in (1.25, 1.5, 1.75):
        report('ellipsoid w=%.1f R=%.2f' % (w, R), w * nx + (2 - w) * ny <= 2 * R + 1e-9)
for r1, r2 in ((1.6, 1.6), (1.8, 1.8), (2.0, 2.0), (2.25, 2.25), (1.5, 2.5), (2.5, 1.5), (1.2, 3.0), (3.0, 1.2), (2.0, 2.6), (2.6, 2.0)):
    report('product |x|^2<=%.2f |sx|^2<=%.2f' % (r1, r2), (nx <= r1 + 1e-9) & (ny <= r2 + 1e-9) & (nx + ny <= 2 * Rbig))
for c1, c2 in ((0.85, 0.85), (0.95, 0.95), (1.05, 1.05), (0.8, 1.2), (1.2, 0.8)):
    report('cube-product max|x_i|<=%.2f max|sx_i|<=%.2f' % (c1, c2), (np.abs(X).max(1) <= c1 + 1e-9) & (np.abs(Y).max(1) <= c2 + 1e-9))
# zonotopes from orthonormal frames
Uf = tofloat(Vd)
tri = [(a, b, c) for a, b in zip(I.tolist(), J.tolist()) for c in range(len(Vd)) if abs(Uf[a] @ Uf[c]) < 1e-9 and abs(Uf[b] @ Uf[c]) < 1e-9 and c > b]
print('orthonormal frames (unordered):', len(tri))
rng = np.random.default_rng(0)
for nfr, m in ((2, 3), (3, 2), (4, 1), (3, 1), (5, 1), (6, 1), (2, 2)):
    best = None
    for trial in range(8):
        fr = rng.choice(len(tri), nfr, replace=False); gens = [Vd[x] for t in fr for x in tri[t]]
        pts = {np.zeros((3, NB), np.int64).tobytes()}
        for g in gens:
            new = set()
            for k in range(1, m + 1):
                for b in pts: new.add((np.frombuffer(b, dtype=np.int64).reshape(3, NB) + k * g).tobytes())
            pts |= new
            if len(pts) > 40000: break
        if len(pts) > 40000: continue
        Q = np.array([np.frombuffer(b, dtype=np.int64).reshape(3, NB) for b in pts])
        sq = squares_by_type(Q, Vd, I, J)
        if best is None or len(sq) / len(Q) > best[2]: best = (len(Q), len(sq), len(sq) / len(Q))
    if best:
        line = '%s zonotope: %d frames, coefficients 0..%d (best of 8 random choices)  points %6d squares %7d ratio %.2f' % (f, nfr, m, *best)
        print(line, flush=True); out.write(line + '\n'); out.flush()
