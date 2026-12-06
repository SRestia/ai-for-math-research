# -*- coding: utf-8 -*-
"""Inert primes: ring hom  Z[1/24][sqrt m] -> F_{p^2} = F_p[s]/(s^2 - m)  (sqrt m -> s), linear-type colourings
c(x) = chi(lam . pi(x)),  lam in P^2(F_{p^2}),  chi ARBITRARY on F_{p^2} (SAT on p^2 variables).
Prefilter: lam.u != 0 for every unit direction.   Usage: python p2_ring2.py <units file> p1,p2,..."""
import sys, time, numpy as np
from pysat.solvers import Solver
from p2_common import load
uf = sys.argv[1]; V, B, C, PA, PB = load(uf)
m = {'Q2': 2, 'Q3': 3, 'Q5': 5, 'Q6': 6}[uf.split('_')[1]]
log = open('p2_ring.log', 'a', encoding='utf-8')
for p in [int(x) for x in sys.argv[2].split(',')]:
    if any((r * r - m) % p == 0 for r in range(p)): print('%s p=%d is not inert' % (uf, p)); continue
    g = int(np.gcd.reduce(np.abs(V).ravel())); den = 24 // g
    if den % p == 0: print('%s p=%d divides the denominator' % (uf, p)); continue
    inv24 = pow(den, -1, p); t0 = time.time()
    U0 = ((V[:, :, 0] // g) * inv24) % p; U1 = ((V[:, :, 1] // g) * inv24) % p          # u = U0 + U1 s
    q = p * p
    el = np.array([(a, b) for a in range(p) for b in range(p)], dtype=np.int64)       # field elements
    one = np.array([1, 0]); zero = np.array([0, 0])
    lam = []
    for y in el:
        for z in el: lam.append((one, y, z))
    for z in el: lam.append((zero, one, z))
    lam.append((zero, zero, one))
    L = np.array(lam, dtype=np.int64)                                               # (nlam, 3, 2)
    # A = sum_i lam_i * u_i  in F_{p^2}
    A0 = (L[:, :, 0] @ U0.T + m * (L[:, :, 1] @ U1.T)) % p
    A1 = (L[:, :, 0] @ U1.T + L[:, :, 1] @ U0.T) % p
    ok = ((A0 != 0) | (A1 != 0)).all(1)
    found = []; ntest = 0
    for i in np.nonzero(ok)[0]:
        ntest += 1
        a = A0[i] * p + A1[i]                                                         # index of the element
        types = set()
        for x, y in zip(a[PA].tolist(), a[PB].tolist()):
            types.add((x, y)); y2 = ((-(y // p)) % p) * p + (-(y % p)) % p; types.add((x, y2))
        addt = lambda e, f: ((e // p + f // p) % p) * p + (e % p + f % p) % p
        edges = set()
        for x, y in types:
            xy = addt(x, y)
            for t in range(q): edges.add(frozenset((t, addt(t, x), addt(t, y), addt(t, xy))))
        if any(len(e) == 1 for e in edges): continue
        S = Solver(name='cadical153', bootstrap_with=[[v + 1 for v in e] for e in edges] + [[-v - 1 for v in e] for e in edges])
        r = S.solve(); mod = S.get_model() if r else None; S.delete()
        if r: found.append((L[i].tolist(), [t for t in range(q) if mod[t] > 0]))
        if time.time() - t0 > 600: break
    line = '%s inert p=%d, F_%d-linear type: %d lam in P^2, %d pass the prefilter, %d tested by SAT, %d admit a colouring %s  %.0fs' % (
        uf, p, q, len(L), int(ok.sum()), ntest, len(found), found[:1], time.time() - t0)
    print(line, flush=True); log.write(time.strftime('%H:%M:%S ') + line + '\n'); log.flush()
    if found: np.save('p2_ring2_found_%s_%d.npy' % (uf.replace('.npy', ''), p), np.array(found, dtype=object), allow_pickle=True)
