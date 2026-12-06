# -*- coding: utf-8 -*-
"""Phase 2 common data for the module M (Q(sqrt2), denominator 4).
Produces p2_M.npz with:
  V   (93,3,2) int: direction u = (V[...,0] + V[...,1]*sqrt2)/24 per coordinate
  B   (6,6) int: LLL-reduced Z-basis of M, rows are flattened (x_r,x_s,y_r,y_s,z_r,z_s) over 24
  C   (93,6) int: coordinates of the directions in basis B  (V.reshape(93,6) == C @ B)
  PA, PB (138,): orthogonal pairs (indices into directions)
"""
import numpy as np, sys, os
from fractions import Fraction

def lll(Bm, emb, delta=0.99):
    """LLL on integer rows Bm using the float quadratic form given by embedding emb (rows -> R^k)."""
    Bm = [list(map(int, r)) for r in Bm]
    n = len(Bm)
    def gso():
        E = np.array([emb(np.array(r, dtype=float)) for r in Bm])
        Q = np.zeros_like(E); mu = np.zeros((n, n))
        for i in range(n):
            Q[i] = E[i]
            for j in range(i):
                mu[i, j] = E[i] @ Q[j] / (Q[j] @ Q[j]); Q[i] -= mu[i, j] * Q[j]
        return Q, mu
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            Q, mu = gso()
            q = int(round(mu[k, j]))
            if q: Bm[k] = [a - q * b for a, b in zip(Bm[k], Bm[j])]
        Q, mu = gso()
        if Q[k] @ Q[k] >= (delta - mu[k, k - 1] ** 2) * (Q[k - 1] @ Q[k - 1]):
            k += 1
        else:
            Bm[k], Bm[k - 1] = Bm[k - 1], Bm[k]; k = max(k - 1, 1)
    return np.array(Bm, dtype=np.int64)

def emb6(r, s=np.sqrt(2.0)):
    """flattened (x_r,x_s,...) over 24 -> R^6 Minkowski embedding (both conjugates), scaled so units have norm^2 = 2."""
    r = r.reshape(3, 2)
    return np.concatenate([(r[:, 0] + s * r[:, 1]) / 24, (r[:, 0] - s * r[:, 1]) / 24])

def build(f='units_Q2_4.npy', out='p2_M.npz', col=1):
    from slab import hnf_basis, coords
    from units import orth_pairs
    Vd = np.load(f)
    Vd, I, J = orth_pairs(np.concatenate([Vd, -Vd]))
    nzc = [c for c in range(8) if Vd[:, :, c].any()]
    assert len(nzc) <= 2 and nzc[0] == 0
    V = Vd[:, :, [0, nzc[-1]]].copy(); col = nzc[-1]
    rows = [V[u].reshape(-1).tolist() for u in range(len(V))]
    hb = hnf_basis(rows)
    B0 = np.array([p for c, p in hb], dtype=np.int64)
    from usq import BASISVAL
    sq = float(BASISVAL[col])
    B = lll(B0, lambda r: emb6(r, sq))
    # coordinates in B: solve exactly
    Binv = np.linalg.inv(B.astype(float))
    C = np.rint(V.reshape(len(V), 6) @ Binv).astype(np.int64)
    assert (C @ B == V.reshape(len(V), 6)).all()
    assert abs(round(np.linalg.det(B.astype(float))) / round(np.linalg.det(B0.astype(float)))) == 1
    np.savez(out, V=V, B=B, C=C, PA=I, PB=J)
    return V, B, C, I, J

def load(f='units_Q2_4.npy'):
    out = 'p2_M.npz' if f == 'units_Q2_4.npy' else 'p2_M_' + f.replace('.npy', '.npz')
    if not os.path.exists(out): build(f, out)
    d = np.load(out)
    return d['V'], d['B'], d['C'], d['PA'], d['PB']

if __name__ == '__main__':
    V, B, C, PA, PB = build()
    print('dirs', len(V), 'pairs', len(PA), 'basis (over 24):'); print(B)
    print('max |C|', np.abs(C).max(), 'L1 norms of C rows: max', np.abs(C).sum(1).max(), 'mean', np.abs(C).sum(1).mean())
    used = np.unique(np.concatenate([PA, PB])); print('directions used in orth pairs:', len(used))
    print('basis Q-values', [float((emb6(b.astype(float)) ** 2).sum() / 2) for b in B])
