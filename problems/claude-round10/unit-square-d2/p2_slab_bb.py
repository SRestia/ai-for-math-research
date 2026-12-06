# -*- coding: utf-8 -*-
"""Rigorous branch-and-bound for real-valued slab colourings of M.

Unknown: t in (R/Z)^6, l(u) = C_u . t mod 1.  Feasible iff ||l(u)|| + ||l(v)|| >= 1/2 for all 138 orthogonal pairs.
Boxes: at depth k (k>=1) the torus is cut into cubes of side 2^-k; cube centre c/S with S = 2^(k+1), c odd integer vector,
half-width 1/S.  For every t in the closed cube |C_u.t - C_u.c/S| <= L1(C_u)/S, so
    ||l(u)|| <= ub_u := min(dist(C_u.c, S Z) + L1(C_u), S/2) / S.
The cube is discarded iff some orthogonal pair has ub_a + ub_b < S/2 (strict, integer arithmetic only => rigorous).
Symmetry t -> -t: only cubes with first coordinate in [0,1/2] are explored (the set of such cubes is a fundamental domain).
Usage: python p2_slab_bb.py <maxdepth> <part> <nparts>
"""
import numpy as np, numba, sys, time
from p2_common import load

@numba.njit(cache=True)
def bb(C, L1, PA, PB, start, maxdepth, counts, surv, nsurvmax):
    nu, n = C.shape
    npair = len(PA)
    # explicit DFS stack: depth, centre (as integer vector at scale S=2^(depth+1))
    stack_c = np.zeros((maxdepth * 64 + 64, n), np.int64)
    stack_d = np.zeros(maxdepth * 64 + 64, np.int64)
    sp = 0
    stack_c[0] = start; stack_d[0] = 1; sp = 1
    ub = np.zeros(nu, np.int64)
    nsurv = 0
    while sp > 0:
        sp -= 1
        d = stack_d[sp]; c = stack_c[sp].copy()
        S = 1 << (d + 1); half = S >> 1
        counts[d, 0] += 1
        for u in range(nu):
            x = 0
            for j in range(n): x += C[u, j] * c[j]
            x %= S
            if x > S - x: x = S - x
            x += L1[u]
            if x > half: x = half
            ub[u] = x
        dead = False
        for p in range(npair):
            if ub[PA[p]] + ub[PB[p]] < half:
                dead = True; break
        if dead:
            counts[d, 1] += 1
            continue
        if d == maxdepth:
            if nsurv < nsurvmax:
                surv[nsurv] = c
            nsurv += 1
            continue
        # children: centre 2c +- 1 at scale 2S
        for m in range(1 << n):
            for j in range(n):
                stack_c[sp, j] = 2 * c[j] + (1 if (m >> j) & 1 else -1)
            stack_d[sp] = d + 1
            sp += 1
    return nsurv

if __name__ == '__main__':
    maxdepth = int(sys.argv[1]); part = int(sys.argv[2]); nparts = int(sys.argv[3])
    uf = sys.argv[4] if len(sys.argv) > 4 else 'units_Q2_4.npy'
    V, B, C, PA, PB = load(uf)
    assert C.shape[1] == 6
    L1 = np.abs(C).sum(1)
    # depth-1 cubes: centres (1 or 3)/4 per coordinate; symmetry: first coordinate centre = 1/4 only
    starts = []
    for m in range(32):
        c = [1] + [1 + 2 * ((m >> j) & 1) for j in range(5)]
        starts.append(c)
    tot = np.zeros((maxdepth + 1, 2), np.int64); ns = 0; t0 = time.time()
    allsurv = []
    for i, c in enumerate(starts):
        if i % nparts != part: continue
        counts = np.zeros((maxdepth + 1, 2), np.int64); surv = np.zeros((100000, 6), np.int64)
        k = bb(C, L1, PA, PB, np.array(c, np.int64), maxdepth, counts, surv, len(surv))
        tot += counts; ns += k
        if k: allsurv.append(surv[:min(k, len(surv))])
        print('start', c, 'visited/discarded per depth', counts[1:].tolist(), 'survivors at max depth', k, '%.0fs' % (time.time() - t0), flush=True)
    line = uf + ' slab B&B part %d/%d maxdepth %d: visited per depth %s, discarded %s, survivors at max depth %d, %.0fs' % (
        part, nparts, maxdepth, tot[1:, 0].tolist(), tot[1:, 1].tolist(), ns, time.time() - t0)
    print(line); open('p2_slab_bb.log', 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
    if allsurv: np.save('p2_slab_bb_surv_%d_%d_%d.npy' % (maxdepth, part, nparts), np.concatenate(allsurv))
