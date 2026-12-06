# c5: independent check of section 9 (t=7, b=31, r=2) of gpt_theory_1.md
# Enumerates ALL multiplicity vectors u: F_11 -> {0..5}, sum 13, 5..7 positive parts
# (inner direction, u_s<=5 since t=7 is longest). No affine normalisation.
import itertools
P = 11
INV = [0] + [pow(i, P - 2, P) for i in range(1, P)]

def esym(u, kmax):
    # elementary symmetric e_1..e_kmax of the root multiset (mod 11) via Newton (k<11)
    p = [0] * (kmax + 1)
    for j in range(1, kmax + 1):
        p[j] = sum(m * pow(s, j, P) for s, m in enumerate(u) if m) % P
    e = [1] + [0] * kmax
    for k in range(1, kmax + 1):
        t = 0
        for i in range(1, k + 1):
            t += (-1) ** (i - 1) * e[k - i] * p[i]
        e[k] = t * INV[k] % P
    return e, p

def poly(u):
    c = [1]
    for s, m in enumerate(u):
        for _ in range(m):
            c = [(a - s * b) % P for a, b in zip(c + [0], [0] + c)]
    return c  # c[j] = coeff of Z^(deg-j)

def comps(n, k, cap):
    if k == 1:
        if n <= cap:
            yield (n,)
        return
    for a in range(min(n, cap) + 1):
        for t in comps(n - a, k - 1, cap):
            yield (a,) + t

types = {}
nsol = 0
bad_sym = []          # K>24 & centroid & not symmetric
nonsym_C7 = []        # sigma1=3=5=7=0 but not symmetric
sym_u0 = set()
m2_38 = set()
cnt = 0
for u in comps(13, 11, 5):
    w = sum(1 for x in u if x)
    if not 5 <= w <= 7:
        continue
    cnt += 1
    e, p = esym(u, 7)
    if e[3] or e[4] or e[5]:
        continue
    nsol += 1
    mu = tuple(sorted((x for x in u if x), reverse=True))
    K = sum(x * x for x in u) - 15
    types[mu] = K
    sym = all(u[s] == u[(-s) % P] for s in range(P))
    if cnt < 0:
        pass
    if e[1] == 0:
        if K > 24 and not sym:
            bad_sym.append(u)
        if e[7] == 0 and not sym:
            nonsym_C7.append(u)
        if sym and u[0] == 1:
            sym_u0.add(mu)
        if K == 38:
            m2_38.add(sum(m * s * s for s, m in enumerate(u)) % P)
    # cross-check missing coefficients with direct product on a sample
    if nsol % 500 == 1:
        c = poly(u)
        assert c[3] == c[4] == c[5] == 0, u

print("vectors enumerated:", cnt, " with missing coeffs:", nsol)
for mu, K in sorted(types.items(), key=lambda x: -x[1]):
    print("  type", mu, "K =", K)
print("max K:", max(types.values()), " types with K>24:", [m for m in types if types[m] > 24])
print("K>24, centroid, NOT symmetric:", bad_sym[:5], len(bad_sym))
print("sigma1=3=4=5=7=0 but not symmetric:", nonsym_C7[:5], len(nonsym_C7))
print("symmetric types with u0=1 (centroid):", sym_u0, [types[m] for m in sym_u0])
print("M2 values on centred K=38 directions:", m2_38)

# Vandermonde claim without the local constraints: any u>=0, sum<=13, u<=5 with p1=p3=p5=p7=0
bad = 0
for d in itertools.product(range(-5, 6), repeat=5):
    if all(sum(dd * pow(s, j, P) for s, dd in zip(range(1, 6), d)) % P == 0 for j in (1, 3, 5, 7)):
        if any(d) and sum(abs(x) for x in d) <= 13:
            bad += 1
print("nonzero Delta with |Delta|<=5, sum|Delta|<=13 solving odd power sums:", bad)
# outer directions
for ext in [(1, 10), (2, 9), (0, 0)]:
    pass
print("h solutions of 98+24h=206, 0<=h<=7:", [h for h in range(8) if 98 + 24 * h == 206])
print("energy sum n=24:", 24 * 24 - 37 * 24 + 528)
