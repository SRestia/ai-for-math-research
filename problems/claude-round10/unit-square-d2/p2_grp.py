# -*- coding: utf-8 -*-
"""A2 (general small quotients): colourings c(p) = chi(l(p)), l : M -> A any homomorphism onto a small abelian group
A = Z/n1 x Z/n2 x ..., chi an ARBITRARY 2-colouring of A.  Exhaustive over all |A|^6 homomorphisms; for each, the set of
admissible chi is the AND of precomputed bitmasks (one per orthogonal pair).  Exact.
Usage: python p2_grp.py <units file> 14 15 16 2x8 2x6 ..."""
import numpy as np, numba, sys, time, itertools
from p2_common import load

def group(ns):
    els = list(itertools.product(*[range(n) for n in ns]))
    idx = {e: i for i, e in enumerate(els)}
    add = np.array([[idx[tuple((x + y) % n for x, y, n in zip(a, b, ns))] for b in els] for a in els], dtype=np.int64)
    return els, add

def good_table(add):
    N = len(add); ncol = 1 << N; W = max(1, ncol // 64)
    chi = ((np.arange(ncol, dtype=np.int64)[:, None] >> np.arange(N)[None, :]) & 1).astype(np.int8)
    good = np.zeros((N, N, W), np.uint64); xs = np.arange(N)
    for a in range(N):
        ca = chi[:, add[xs, a]]
        for b in range(N):
            s = chi + ca + chi[:, add[xs, b]] + chi[:, add[add[xs, a], b]]
            ok = ~((s == 0) | (s == 4)).any(1)
            bits = np.zeros(W * 64, bool); bits[:ncol] = ok
            good[a, b] = np.packbits(bits.reshape(W, 64), axis=1, bitorder='little').view(np.uint64).reshape(W)
    return good

@numba.njit(cache=True)
def search(C, PA, PB, ns, good, order):
    nu, n = C.shape; k = len(ns); N = good.shape[0]; W = good.shape[2]
    total = N ** n
    nsol = 0; first = -1; best = 0
    comp = np.zeros((N, k), np.int64)                      # components of each group element (mixed radix, last fastest)
    for e in range(N):
        x = e
        for j in range(k - 1, -1, -1):
            comp[e, j] = x % ns[j]; x //= ns[j]
    val = np.zeros(nu, np.int64); t = np.zeros(n, np.int64); acc = np.zeros(W, np.uint64)
    for idx in range(total):
        x = idx
        for j in range(n):
            t[j] = x % N; x //= N
        for u in range(nu):
            e = 0
            for c in range(k):
                s = 0
                for j in range(n): s += C[u, j] * comp[t[j], c]
                e = e * ns[c] + s % ns[c]
            val[u] = e
        p0 = order[0]
        for w in range(W): acc[w] = good[val[PA[p0]], val[PB[p0]], w]
        alive = True; depth = 0
        for q in range(1, len(order)):
            p = order[q]
            g = good[val[PA[p]], val[PB[p]]]
            nz = False
            for w in range(W):
                acc[w] &= g[w]
                if acc[w] != 0: nz = True
            if not nz:
                alive = False; depth = q; break
        if alive:
            nsol += 1
            if first < 0: first = idx
        elif depth > best: best = depth
    return nsol, first, best

if __name__ == '__main__':
    uf = sys.argv[1]; V, B, C, PA, PB = load(uf)
    logf = open('p2_multi.log', 'a', encoding='utf-8')
    for spec in sys.argv[2:]:
        ns = [int(x) for x in spec.split('x')]
        els, add = group(ns); t0 = time.time(); good = good_table(add)
        order = np.arange(len(PA))
        nsol, first, best = search(C, PA, PB, np.array(ns, np.int64), good, order)
        line = '%s quotient A = Z/%s (|A|=%d) with ARBITRARY chi: %d of %d homs admit a colouring (first idx %d); deepest pair index %d/%d; %.0fs' % (
            uf, ' x Z/'.join(map(str, ns)), len(els), nsol, len(els) ** C.shape[1], first, best, len(PA), time.time() - t0)
        print(line, flush=True); logf.write(time.strftime('%H:%M:%S ') + line + '\n'); logf.flush()
