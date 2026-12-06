# -*- coding: utf-8 -*-
"""Self-contained check of the F_7 colouring (no imports from the other project files except numpy).
(1) In F_7^3:  c(x) = 1 iff lam.x in {3,5,6}, lam = (1,2,3).  For every x and every ordered pair (u,v) with
    u.u = v.v = 1, u.v = 0 (mod 7) the set {x, x+u, x+v, x+u+v} is not monochromatic.
(2) Pull-back to the module M (coordinates (a + b*sqrt2)/24 with integers a, b): sqrt2 -> 3, 1/24 -> 24^-1 mod 7.
    For each saved window: re-verify every square exactly (own integer arithmetic) and count monochromatic squares."""
import itertools, sys, numpy as np
p = 7; lam = (1, 2, 3); RED = {3, 5, 6}
assert sum(l * l for l in lam) % p == 0
U = [u for u in itertools.product(range(p), repeat=3) if sum(t * t for t in u) % p == 1]
pairs = [(u, v) for u in U for v in U if sum(a * b for a, b in zip(u, v)) % p == 0]
bad = 0; types = set()
for u, v in pairs:
    a = sum(l * t for l, t in zip(lam, u)) % p; b = sum(l * t for l, t in zip(lam, v)) % p
    types.add((a, b))
    for t in range(p):          # t = lam.x ; all values occur
        vals = [t, (t + a) % p, (t + b) % p, (t + a + b) % p]
        k = sum(1 for z in vals if z in RED)
        bad += (k == 0 or k == 4)
print('F_7^3: %d unit vectors, %d ordered orthonormal pairs, %d (a,b) types; monochromatic (pair, t) cases: %d' % (len(U), len(pairs), len(types), bad))
print('  all types have a, b, a+b, a-b nonzero:', all(a and b and (a + b) % p and (a - b) % p for a, b in types))
inv24 = pow(24, -1, p); r = 3; assert (r * r - 2) % p == 0
for tag in sys.argv[1:]:
    P = np.load('cnf/%s.points.npy' % tag); E = np.load('cnf/%s.squares.npy' % tag)
    assert not P[:, :, 2:].any()
    A = P[:, :, 0].astype(object); B = P[:, :, 1].astype(object)
    def dot(i, j, k, l):
        a1 = A[i] - A[j]; b1 = B[i] - B[j]; a2 = A[k] - A[l]; b2 = B[k] - B[l]
        return int((a1 * a2 + 2 * b1 * b2).sum()), int((a1 * b2 + b1 * a2).sum())
    notsq = 0
    for q0, q1, q2, q3 in E.tolist():
        ok = dot(q1, q0, q1, q0) == (576, 0) and dot(q3, q0, q3, q0) == (576, 0) and dot(q1, q0, q3, q0) == (0, 0)
        ok = ok and (A[q1] + A[q3] - A[q0] == A[q2]).all() and (B[q1] + B[q3] - B[q0] == B[q2]).all() and len({q0, q1, q2, q3}) == 4
        notsq += not ok
    red = (P[:, :, 0].astype(np.int64) + r * P[:, :, 1].astype(np.int64)) % p * inv24 % p       # coordinates in F_7
    val = (red * np.array(lam)).sum(1) % p
    c = np.isin(val, list(RED)).astype(int); s = c[E].sum(1)
    print('window %s: %d points, %d squares, not exact unit squares: %d, monochromatic under the F_7 colouring: %d, red/blue %d/%d' % (
        tag, len(P), len(E), notsq, int(((s == 0) | (s == 4)).sum()), int(c.sum()), int(len(c) - c.sum())))
