# -*- coding: utf-8 -*-
"""Independent verification of cyclic-quotient colourings c(p) = chi(l(p)), l : M -> Z/N, chi arbitrary.
Plain python integers; does not use numba code of p2_multi.  Usage: python p2_z7_verify.py N [units file] [window tags...]"""
import sys, itertools, numpy as np
from p2_common import load
N = int(sys.argv[1]); uf = sys.argv[2] if len(sys.argv) > 2 else 'units_Q2_4.npy'
V, B, C, PA, PB = load(uf)
C = C.tolist(); n = len(C[0]); pairs = list(zip(PA.tolist(), PB.tolist()))
sols = []
for t in itertools.product(range(N), repeat=n):
    val = [sum(c * x for c, x in zip(row, t)) % N for row in C]
    ab = set()
    for i, j in pairs:
        a, b = val[i], val[j]
        if a == 0 and b == 0: ab = None; break
        ab.add((a, b))
    if ab is None: continue
    # quick necessary filter then brute force over chi
    edges = set()
    for a, b in ab:
        for x in range(N):
            edges.add(frozenset(((x) % N, (x + a) % N, (x + b) % N, (x + a + b) % N)))
    masks = [sum(1 << v for v in e) for e in edges]
    good = [chi for chi in range(1, (1 << N) - 1) if all((chi & m) != 0 and (chi & m) != m for m in masks)]
    if good: sols.append((t, good, len(ab)))
print('N=%d: %d homs with a valid chi' % (N, len(sols)))
for t, good, k in sols[:6]:
    print(' t =', t, ' distinct (a,b) types:', k, ' chi sets:', [[x for x in range(N) if (g >> x) & 1] for g in good])
if sols:
    import pickle; pickle.dump(sols, open('p2_cyc_solutions_%s_%d.pkl' % (uf.replace('.npy', ''), N), 'wb'))
    t, good, k = sols[0]; chi = good[0]
    Bq = B.astype(object)
    from fractions import Fraction
    Binv = np.array([[Fraction(int(x)) for x in row] for row in B.tolist()], dtype=object)
    import sympy
    Binv = np.array(sympy.Matrix(B.tolist()).inv().tolist(), dtype=object)
    for tag in sys.argv[3:]:
        P = np.load('cnf/%s.points.npy' % tag); E = np.load('cnf/%s.squares.npy' % tag)
        col_idx = [c for c in range(8) if P[:, :, c].any()]
        flat = P[:, :, [0, col_idx[-1]]].reshape(len(P), 6).astype(object)
        co = flat.dot(Binv)
        assert all(x.q == 1 for x in co.ravel()), 'point not in module'
        l = np.array([[int(x) for x in r] for r in co], dtype=np.int64) @ np.array(t) % N
        c = (chi >> l) & 1
        s = c[E].sum(1)
        print(' window %s: points %d squares %d, monochromatic under c = chi(l(p)): %d ; colour counts %s' % (tag, len(P), len(E), int(((s == 0) | (s == 4)).sum()), np.bincount(c).tolist()))
