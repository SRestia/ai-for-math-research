# c3: checks for sections 4 and 6 of gpt_theory_1.md (b=31, k=7)
from fractions import Fraction
from itertools import product
p = 11

def polymul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i+j] = (c[i+j] + x*y) % p
    return c

def lin(s):  # z - s, coefficient list low->high
    return [(-s) % p, 1]

# ---- energy sums (4)
for r in range(5):
    n = 22 + r
    print("r", r, "n", n, "n^2-37n+528 =", n*n - 37*n + 528)

# brute-force identity sum_d K_d = n^2-37n+528 on random affine sets
import random
random.seed(1)
dirs = [('v',)] + [('m', m) for m in range(p)]
def intercept(d, a):
    x, y = a
    if d[0] == 'v':
        return x
    return (y - d[1]*x) % p
for trial in range(200):
    n = random.randint(15, 40)
    A = random.sample([(x, y) for x in range(p) for y in range(p)], n)
    tot = 0
    for d in dirs:
        N = [0]*p
        for a in A:
            N[intercept(d, a)] += 1
        tot += sum((v-2)**2 for v in N)
    assert tot == n*n - 37*n + 528, (n, tot)
    # reconstruction
    for X in [(x, y) for x in range(p) for y in range(p)]:
        s = 0
        for d in dirs:
            s += sum(1 for a in A if intercept(d, a) == intercept(d, X))
        assert s == n + 11*(X in A)
print("energy & reconstruction identities OK on random sets")

# C_j vs E_d coefficient, random check for j<=9
for trial in range(200):
    r = random.randint(0, 4)
    n = 22 + r
    # random N_s >= 1 summing to n
    while True:
        N = [1]*p
        for _ in range(n - p):
            N[random.randrange(p)] += 1
        break
    full = [1]
    for s in range(p):
        for _ in range(N[s]):
            full = polymul(full, lin(s))
    E = [1]
    for s in range(p):
        for _ in range(N[s]-1):
            E = polymul(E, lin(s))
    # full = Z^n + sum C_j Z^{n-j}
    for j in range(1, 10):
        assert full[n-j] == E[len(E)-1-j], (j,)
print("C_j = j-th coefficient of E_d from top, j<=9: OK")

# ---- Section 6: four e=4 lines at an inner point
def det3(M):
    a, b, c = M[0]; d, e, f = M[1]; g, h, i = M[2]
    return (a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)) % p
inv = lambda x: pow(x, p-2, p)
orb = set()
for lam in range(2, p):
    H = [1]
    for _ in range(4):
        H = polymul(H, lin(1)); H = polymul(H, lin(lam))
    h = lambda j: H[j] if 0 <= j < len(H) else 0
    M = [[h(4), h(3), h(2)], [h(5), h(4), h(3)], [h(6), h(5), h(4)]]
    print("lambda", lam, "matrix", M, "det mod 11", det3(M))
# direct: for every lambda and every Q of degree<=2 (nonzero), check missing coeffs fail
bad = []
for lam in range(2, p):
    base = [0]*4 + [1]
    for _ in range(4):
        base = polymul(base, lin(1)); base = polymul(base, lin(lam))
    for q in product(range(p), repeat=3):
        if q == (0, 0, 0):
            continue
        G = polymul(base, list(q))
        G += [0]*(20 - len(G))
        if G[8] == G[9] == G[10] == 0:
            bad.append((lam, q))
print("four-e=4 counterexamples:", bad)

# ---- Section 6: exhaustive local enumeration at an inner point for t=6:
# binary forms of degree 18 on PG(1,11), all mults <= 4, missing X-exponents 8,9,10.
# Normalize three largest-multiplicity points to inf,0,1 (PGL(2,11) sharply 3-transitive).
# affine polynomial G(z,1) = prod (z-s)^{m_s}, degree 18-m_inf; need [z^8]=[z^9]=[z^10]=0.
pts = [s for s in range(2, p)]
valid = {}
def rec(idx, rem, cap, poly, mults):
    if idx == len(pts):
        if rem == 0:
            P = poly + [0]*(20 - len(poly))
            if P[8] == P[9] == P[10] == 0:
                key = tuple(sorted([x for x in mults if x > 0], reverse=True))
                valid[key] = valid.get(key, 0) + 1
        return
    left = len(pts) - idx
    if rem > left*cap:
        return
    for m in range(0, min(cap, rem)+1):
        q = poly
        for _ in range(m):
            q = polymul(q, lin(pts[idx]))
        rec(idx+1, rem-m, cap, q, mults + [m])
for minf in range(1, 5):
    for m0 in range(1, minf+1):
        for m1 in range(1, m0+1):
            rem = 18 - minf - m0 - m1
            if rem < 0:
                continue
            poly = [1]
            for _ in range(m0):
                poly = polymul(poly, lin(0))
            for _ in range(m1):
                poly = polymul(poly, lin(1))
            rec(0, rem, m1, poly, [minf, m0, m1])
f = lambda e: Fraction(e, 2+e)
print("valid local patterns (parts<=4):")
best = None
for key in sorted(valid, key=lambda k: sum(f(e) for e in k)):
    val = sum(f(e) for e in key)
    print(key, "v=", len(key), "sum e/(2+e) =", val, float(val), "count", valid[key])
    if len(key) < 12 and (best is None or val < best):
        best = val
print("min over non-deletable (v<12):", best, float(best), " 106/31 =", float(Fraction(106, 31)))
print("103/30 =", float(Fraction(103, 30)))
