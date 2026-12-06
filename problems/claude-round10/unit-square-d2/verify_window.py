# independent check of a saved window: every listed square is an exact unit square (own arithmetic in Z[sqrt2]/24),
# and (if a colouring file exists) no square is monochromatic.
import sys, os, numpy as np
tag = sys.argv[1]
P = np.load('cnf/%s.points.npy' % tag); E = np.load('cnf/%s.squares.npy' % tag)
assert not P[:, :, 2:].any(), 'coordinates outside Q(sqrt2)'
A = P[:, :, 0].astype(object); B = P[:, :, 1].astype(object)          # coordinate = (A + B*sqrt2)/24
def dot(i, j, k, l):   # (P_i - P_j).(P_k - P_l) as (rational part, sqrt2 part) * 576
    a1 = A[i] - A[j]; b1 = B[i] - B[j]; a2 = A[k] - A[l]; b2 = B[k] - B[l]
    return int((a1 * a2 + 2 * b1 * b2).sum()), int((a1 * b2 + b1 * a2).sum())
bad = 0
for p, q, s, r in E.tolist():
    ok = dot(q, p, q, p) == (576, 0) and dot(r, p, r, p) == (576, 0) and dot(q, p, r, p) == (0, 0)
    ok = ok and (A[q] + A[r] - A[p] == A[s]).all() and (B[q] + B[r] - B[p] == B[s]).all() and len({p, q, r, s}) == 4
    bad += not ok
print(tag, 'points', len(P), 'squares', len(E), 'not exact unit squares:', bad, '| distinct squares:', len(set(tuple(sorted(x)) for x in E.tolist())))
f = 'cnf/%s.colouring.npy' % tag
if os.path.exists(f):
    c = np.load(f)[E]; print('  colouring: monochromatic squares =', int(((c.sum(1) == 0) | (c.sum(1) == 4)).sum()), '; colour counts', np.bincount(np.load(f)).tolist())
