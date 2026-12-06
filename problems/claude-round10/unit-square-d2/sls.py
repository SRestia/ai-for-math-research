# -*- coding: utf-8 -*-
"""WalkSAT-style local search for 2-colourings with no monochromatic hyperedge (NAE-4)."""
import numpy as np, numba, time

@numba.njit(cache=True)
def _walk(n, E, vptr, vedges, col, maxflips, noise, seed):
    np.random.seed(seed)
    m = E.shape[0]
    cnt = np.zeros(m, np.int64)
    for e in range(m):
        cnt[e] = col[E[e, 0]] + col[E[e, 1]] + col[E[e, 2]] + col[E[e, 3]]
    bad = np.empty(m, np.int64); pos = -np.ones(m, np.int64); nb = 0
    for e in range(m):
        if cnt[e] == 0 or cnt[e] == 4:
            bad[nb] = e; pos[e] = nb; nb += 1
    best = nb
    bestcol = col.copy()
    for it in range(maxflips):
        if nb == 0:
            return 0, it
        e = bad[np.random.randint(nb)]
        # choose variable
        if np.random.random() < noise:
            v = E[e, np.random.randint(4)]
        else:
            bv = -1; bb = 1 << 60
            for k in range(4):
                w = E[e, k]
                br = 0
                for idx in range(vptr[w], vptr[w + 1]):
                    f = vedges[idx]
                    if col[w] == 1 and cnt[f] == 1: br += 1
                    elif col[w] == 0 and cnt[f] == 3: br += 1
                if br < bb or (br == bb and np.random.random() < 0.5):
                    bb = br; bv = w
            v = bv
        d = 1 - 2 * col[v]
        col[v] += d
        for idx in range(vptr[v], vptr[v + 1]):
            f = vedges[idx]
            was = cnt[f] == 0 or cnt[f] == 4
            cnt[f] += d
            now = cnt[f] == 0 or cnt[f] == 4
            if was and not now:
                p = pos[f]; last = bad[nb - 1]; bad[p] = last; pos[last] = p; pos[f] = -1; nb -= 1
            elif now and not was:
                bad[nb] = f; pos[f] = nb; nb += 1
        if nb < best:
            best = nb
    return best, maxflips

def walksat(n, E, maxflips=20_000_000, noise=0.2, seed=0, tries=3):
    E = np.ascontiguousarray(E, dtype=np.int64)
    order = np.argsort(E.ravel(), kind='stable')
    vedges = (order // 4).astype(np.int64)
    counts = np.bincount(E.ravel(), minlength=n)
    vptr = np.zeros(n + 1, np.int64); vptr[1:] = np.cumsum(counts)
    rng = np.random.default_rng(seed)
    bestall = 10**9
    for t in range(tries):
        col = rng.integers(0, 2, size=n).astype(np.int64)
        best, it = _walk(n, E, vptr, vedges, col, maxflips, noise, seed + t)
        if best == 0:
            return 0, col
        bestall = min(bestall, best)
    return bestall, None
