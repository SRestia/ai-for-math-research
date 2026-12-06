# -*- coding: utf-8 -*-
"""D3 helper: the 1696 square-free colourings of the 24-cell up to its symmetry group (order 1152) and colour swap."""
import itertools, numpy as np
V = [tuple(s * 2 if i == j else 0 for j in range(4)) for i in range(4) for s in (1, -1)] + list(itertools.product((1, -1), repeat=4))
V = np.array(V); n = 24; idx = {tuple(v): i for i, v in enumerate(V.tolist())}
G = V @ V.T
diag = [(i, j) for i in range(n) for j in range(i + 1, n) if G[i, j] == 0]
mid = {}
for i, j in diag: mid.setdefault(tuple(V[i] + V[j]), []).append((i, j))
octa = list(mid.values()); sq = [a + b for o in octa for a, b in itertools.combinations(o, 2)]
masks = [sum(1 << v for v in s) for s in sq]
def perm_of(M):
    W = V @ M.T
    return tuple(idx[tuple(w)] for w in (W // 2 if (W % 2 == 0).all() else W).tolist())
I4 = np.eye(4, dtype=int)
gens = [I4[[1, 0, 2, 3]], I4[[1, 2, 3, 0]], np.diag([-1, 1, 1, 1])]
H = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
def perm_H():
    W = (V @ H.T) // 2; return tuple(idx[tuple(w)] for w in W.tolist())
gp = [perm_of(g * 2) if False else tuple(idx[tuple(w)] for w in (V @ g.T).tolist()) for g in gens] + [perm_H()]
grp = {tuple(range(n))}; fr = list(grp)
while fr:
    new = []
    for g in fr:
        for h in gp:
            k = tuple(h[g[i]] for i in range(n))
            if k not in grp: grp.add(k); new.append(k)
    fr = new
print('symmetry group order', len(grp))
assert all(tuple(sorted(g[v] for v in s)) in set(tuple(sorted(t)) for t in sq) for g in list(grp)[:50] for s in sq)
good = []
for start in range(0, 1 << 24, 1 << 20):
    c = np.arange(start, start + (1 << 20), dtype=np.int64); ok = np.ones(len(c), bool)
    for m in masks:
        x = c & m; ok &= (x != 0) & (x != m)
    good += c[ok].tolist()
good = set(good); print('square-free colourings', len(good))
def act(g, c):
    r = 0
    for i in range(n):
        if (c >> i) & 1: r |= 1 << g[i]
    return r
full = (1 << 24) - 1; seen = set(); orbits = []
for c in sorted(good):
    if c in seen: continue
    orb = set()
    for g in grp:
        d = act(g, c); orb.add(d); orb.add(full ^ d)
    assert orb <= good
    seen |= orb
    red = bin(c).count('1')
    # axis statistics: per octahedron number of all-red / all-blue / mixed axes
    stat = {}
    for o in octa:
        k = tuple(sorted(('R' if ((c >> a) & 1) and ((c >> b) & 1) else 'B' if not ((c >> a) & 1) and not ((c >> b) & 1) else 'm') for a, b in o))
        stat[''.join(k)] = stat.get(''.join(k), 0) + 1
    orbits.append((len(orb), min(red, 24 - red), dict(sorted(stat.items()))))
print('orbits under symmetry and colour swap: %d' % len(orbits))
for o in sorted(orbits, reverse=True): print('  orbit size %4d, minority colour %2d points, octahedra by axis types (R=all red, B=all blue, m=mixed): %s' % o)
