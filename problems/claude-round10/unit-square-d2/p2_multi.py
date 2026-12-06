# -*- coding: utf-8 -*-
"""A2: colourings of M of the form c(p) = chi(l(p)), l additive into a small group, chi a fixed or arbitrary 2-colouring.
 mode cyc N      : l : M -> Z/N (all N^6 homs), chi ARBITRARY on Z/N (exhaustive; bitmask over the 2^N colourings). Exact.
 mode grid N pat : l : M -> (Z/N)^2, chi a fixed pattern on the N x N torus; simulated annealing over t in (Z/N)^12;
                   score = number of (pair, x) with a monochromatic square.  score 0 => colouring of M.
"""
import numpy as np, numba, sys, time
from p2_common import load

@numba.njit(cache=True)
def cyc_search(C, PA, PB, N, good, part, nparts):
    # good[a, b, w] : bitmask words over colourings chi (index = bits of chi) that have no mono {x,x+a,x+b,x+a+b}
    nu, n = C.shape
    W = good.shape[2]
    total = N ** n
    nsol = 0; best = 0; first = -1
    val = np.zeros(nu, np.int64); t = np.zeros(n, np.int64)
    acc = np.zeros(W, np.uint64)
    for idx in range(part, total, nparts):
        x = idx
        for j in range(n):
            t[j] = x % N; x //= N
        for u in range(nu):
            s = 0
            for j in range(n): s += C[u, j] * t[j]
            val[u] = s % N
        for w in range(W): acc[w] = good[val[PA[0]], val[PB[0]], w]
        alive = True; depth = 0
        for p in range(1, len(PA)):
            g = good[val[PA[p]], val[PB[p]]]
            nz = False
            for w in range(W):
                acc[w] &= g[w]
                if acc[w] != 0: nz = True
            if not nz:
                alive = False; depth = p; break
        if alive:
            nsol += 1
            if first < 0: first = idx
        elif depth > best: best = depth
    return nsol, first, best

def good_table(N):
    ncol = 1 << N
    chi = ((np.arange(ncol, dtype=np.int64)[:, None] >> np.arange(N)[None, :]) & 1).astype(np.int8)   # (ncol, N)
    W = max(1, ncol // 64)
    good = np.zeros((N, N, W), np.uint64)
    xs = np.arange(N)
    for a in range(N):
        for b in range(N):
            s = chi[:, xs] + chi[:, (xs + a) % N] + chi[:, (xs + b) % N] + chi[:, (xs + a + b) % N]
            ok = ~((s == 0) | (s == 4)).any(1)
            bits = np.zeros(W * 64, bool); bits[:ncol] = ok
            good[a, b] = np.packbits(bits.reshape(W, 64), axis=1, bitorder='little').view(np.uint64).reshape(W)
    return good

@numba.njit(cache=True)
def grid_score(C, PA, PB, N, t, chi):
    nu, n = C.shape
    sc = 0
    for p in range(len(PA)):
        a0 = 0; a1 = 0; b0 = 0; b1 = 0
        for j in range(n):
            a0 += C[PA[p], j] * t[j]; a1 += C[PA[p], j] * t[n + j]
            b0 += C[PB[p], j] * t[j]; b1 += C[PB[p], j] * t[n + j]
        a0 %= N; a1 %= N; b0 %= N; b1 %= N
        for x in range(N):
            for y in range(N):
                s = chi[x, y] + chi[(x + a0) % N, (y + a1) % N] + chi[(x + b0) % N, (y + b1) % N] + chi[(x + a0 + b0) % N, (y + a1 + b1) % N]
                if s == 0 or s == 4: sc += 1
    return sc

@numba.njit(cache=True)
def grid_sa(C, PA, PB, N, chi, iters, T0, seed):
    np.random.seed(seed)
    n = C.shape[1]
    t = np.random.randint(0, N, 2 * n)
    cur = grid_score(C, PA, PB, N, t, chi); best = cur; bt = t.copy()
    for it in range(iters):
        T = T0 * (1.0 - it / iters) + 1e-3
        j = np.random.randint(2 * n); old = t[j]
        t[j] = np.random.randint(N)
        new = grid_score(C, PA, PB, N, t, chi)
        if new <= cur or np.random.random() < np.exp((cur - new) / T):
            cur = new
            if cur < best:
                best = cur; bt = t.copy()
                if best == 0: break
        else:
            t[j] = old
    return best, bt

def pattern(name, N):
    x = np.arange(N)[:, None]; y = np.arange(N)[None, :]
    h = lambda z: ((z % N) < N // 2).astype(np.int64)
    if name == 'checker': return h(x) ^ h(y)
    if name == 'brick': return np.where(h(y) == 1, h(x), h(x + N // 4))
    if name == 'brick3': return h(x + (N // 3) * ((3 * y) // N))          # three rows, each shifted by a third
    if name == 'stair': return h(x + (N // 4) * ((4 * y) // N) * 0 + ((4 * y) // N) * (N // 8))   # four rows shifted by 1/8 each
    if name == 'quarter': return ((x % N < N // 2) & (y % N < N // 2)).astype(np.int64) | ((x % N >= N // 2) & (y % N >= N // 2) & ((x + y) % 2 == 0)).astype(np.int64)
    if name == 'hstripe': return h(x) + 0 * y                               # control: 1-D slab (must fail, by A1)
    raise ValueError(name)

if __name__ == '__main__':
    mode = sys.argv[1]
    uf = 'units_Q2_4.npy'
    for a in sys.argv:
        if a.startswith('units_'): uf = a
    V, B, C, PA, PB = load(uf)
    logf = open('p2_multi.log', 'a', encoding='utf-8')
    if mode == 'cyc':
        for N in [int(x) for x in sys.argv[2].split(',')]:
            t0 = time.time(); good = good_table(N)
            nsol, first, best = cyc_search(C, PA, PB, N, good, 0, 1)
            line = '%s cyclic quotient Z/%d with ARBITRARY chi: %d of %d homs admit a colouring (first idx %d); deepest pair index reached %d/%d; %.0fs' % (
                uf, N, nsol, N ** C.shape[1], first, best, len(PA), time.time() - t0)
            print(line, flush=True); logf.write(time.strftime('%H:%M:%S ') + line + '\n'); logf.flush()
    elif mode == 'grid':
        N = int(sys.argv[2]); pat = sys.argv[3]; iters = int(float(sys.argv[4])); nrest = int(sys.argv[5])
        chi = pattern(pat, N); t0 = time.time(); res = []
        for s in range(nrest):
            best, bt = grid_sa(C, PA, PB, N, chi, iters, 30.0, s)
            res.append(best)
            if best == 0:
                print('FOUND', bt.tolist()); np.save('p2_multi_found_%s_%d.npy' % (pat, N), bt); break
        line = '%s grid (Z/%d)^2 pattern %s (balance %d/%d): SA %d iters x %d restarts, best scores %s (max possible %d); %.0fs' % (
            uf, N, pat, int(chi.sum()), N * N, iters, len(res), sorted(res)[:8], len(PA) * N * N, time.time() - t0)
        print(line, flush=True); logf.write(time.strftime('%H:%M:%S ') + line + '\n')
