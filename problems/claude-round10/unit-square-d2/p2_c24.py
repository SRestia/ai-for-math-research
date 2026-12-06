# -*- coding: utf-8 -*-
"""D3 helper: the 24-cell (unit circumradius, edge 1).  Vertices x2: permutations of (+-2,0,0,0) and (+-1,+-1,+-1,+-1).
Unit squares = equatorial squares of the 24 octahedral cells.  Enumerate all 2^24 colourings with no monochromatic square."""
import itertools, numpy as np
V = [tuple(s * 2 if i == j else 0 for j in range(4)) for i in range(4) for s in (1, -1)] + list(itertools.product((1, -1), repeat=4))
V = np.array(V); n = len(V); G = V @ V.T          # inner products x4: 2 <=> 1/2 (distance 1), 0 <=> orthogonal
diag = [(i, j) for i in range(n) for j in range(i + 1, n) if G[i, j] == 0]
mid = {}
for i, j in diag: mid.setdefault(tuple(V[i] + V[j]), []).append((i, j))
octa = list(mid.values())
print('vertices', n, 'orthogonal pairs', len(diag), 'midpoints (octahedra)', len(octa), 'axes per octahedron', set(len(o) for o in octa))
sq = []
for o in octa:
    for a, b in itertools.combinations(o, 2):
        assert all(G[x, y] == 2 for x in a for y in b)
        sq.append(a + b)
sq = np.array(sq); print('unit squares', len(sq))
cell16 = [list(range(8)), [i for i in range(8, 24) if (V[i] < 0).sum() % 2 == 0], [i for i in range(8, 24) if (V[i] < 0).sum() % 2 == 1]]
good_counts = {}; total = 0; profile = {}
masks = np.array([sum(1 << int(v) for v in s) for s in sq], dtype=np.int64)
for start in range(0, 1 << 24, 1 << 20):
    c = np.arange(start, start + (1 << 20), dtype=np.int64)
    ok = np.ones(len(c), bool)
    for m in masks:
        x = c & m; ok &= (x != 0) & (x != m)
    g = c[ok]; total += len(g)
    bits = ((g[:, None] >> np.arange(24)[None, :]) & 1)
    r = bits.sum(1)
    for k, v in zip(*np.unique(r, return_counts=True)): good_counts[int(k)] = good_counts.get(int(k), 0) + int(v)
    pr = np.sort(np.stack([bits[:, cc].sum(1) for cc in cell16], axis=1), axis=1)
    for k, v in zip(*np.unique(pr, axis=0, return_counts=True)): profile[tuple(int(t) for t in k)] = profile.get(tuple(int(t) for t in k), 0) + int(v)
print('colourings of the 24-cell with no monochromatic unit square: %d of %d' % (total, 1 << 24))
print('by number of red vertices:', dict(sorted(good_counts.items())))
print('by sorted red counts on the three 16-cells:', dict(sorted(profile.items())))
