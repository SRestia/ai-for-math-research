# c4_: independent checks for sections 7 (t=8) and 8 (t=9) of gpt_theory_1.md
# Single-threaded, pure python.
from itertools import combinations, product
from collections import Counter, defaultdict
p = 11
SQ = {(x * x) % p for x in range(1, p)}

def polymul_roots(u):
    # u: dict s->mult; returns coefficient list c[0..deg] of prod (Z-s)^m, c[i]=[Z^i]
    c = [1]
    for s, m in u.items():
        for _ in range(m):
            nc = [0] * (len(c) + 1)
            for i, a in enumerate(c):
                nc[i + 1] = (nc[i + 1] + a) % p
                nc[i] = (nc[i] - s * a) % p
            c = nc
    return c

def compositions(total, slots, w):
    # choose w positions among slots, positive mults summing to total
    for pos in combinations(range(slots), w):
        def rec(i, rem):
            if i == w - 1:
                yield (rem,)
                return
            for a in range(1, rem - (w - 1 - i) + 1):
                for t in rec(i + 1, rem - a):
                    yield (a,) + t
        for ms in rec(0, total):
            yield dict(zip(pos, ms))

def scan(r, cap):
    """All local root multisets with sum 11+r, 5..7 positive parts, parts<=cap,
    satisfying [Z^8]=[Z^9]=[Z^10]=0 (deg E = 11+r)."""
    deg = 11 + r
    found = []
    for w in (5, 6, 7):
        for u in compositions(deg, p, w):
            if max(u.values()) > cap:
                continue
            c = polymul_roots(u)
            if c[8] == 0 and c[9] == 0 and c[10] == 0:
                found.append(u)
    return found

def typ(u):
    return tuple(sorted(u.values(), reverse=True))

def K(u, r):
    return sum(m * m for m in u.values()) - 11 - 2 * r

res = {}
for r, cap in ((0, 7), (1, 6), (1, 7)):
    f = scan(r, cap)
    res[(r, cap)] = f
    T = Counter(typ(u) for u in f)
    print("r=%d cap=%d types:" % (r, cap), sorted(((t, K(dict(enumerate(t)), r), n) for t, n in T.items()), key=lambda x: -x[1]))

# ---- Section 7 checks (r=1, cap 6) ----
f1 = res[(1, 6)]
heavy = [u for u in f1 if max(u.values()) == 6]
nonheavy = [u for u in f1 if max(u.values()) < 6]
print("sec7: max K heavy", max(K(u, 1) for u in heavy), "max K nonheavy", max(K(u, 1) for u in nonheavy))
for h in range(9):
    if 31 * h + 21 * (8 - h) >= 202:
        print("sec7: smallest h allowed by energy:", h); break
# heavy lemma: if C1=[Z^11]E=0 then 1<=u_0<=2
bad = []
for u in heavy:
    c = polymul_roots(u)
    if c[11] == 0:
        u0 = u.get(0, 0)
        if not (1 <= u0 <= 2):
            bad.append(u)
print("sec7: heavy dirs with C1=0:", sum(1 for u in heavy if polymul_roots(u)[11] == 0), "violating 1<=u0<=2:", len(bad))
# exhaustive check of the final count: 4 outer N0=3, h heavy N0 in{2,3}, 8-h nonheavy N0>=1,
# need total 34 and at least 4 two-lines (N0=1 among inner non-heavy)
ok = False
for h in range(4, 9):
    for heavyN in product((2, 3), repeat=h):
        for nhN in product(range(1, 9), repeat=8 - h):
            if 12 + sum(heavyN) + sum(nhN) == 34 and sum(1 for x in nhN if x == 1) >= 4:
                ok = True
print("sec7: final count feasible?", ok)

# ---- Section 8 checks (r=0, cap 7) ----
f0 = res[(0, 7)]
H = [u for u in f0 if typ(u) == (6, 1, 1, 1, 1, 1)]
# H-type: C4 = [Z^7]E = 0 ?
print("sec8: H-type count", len(H), "all have [Z^7]=0:", all(polymul_roots(u)[7] == 0 for u in H))
# H-type shape (Z-c)^11 - eps (Z-c)^6
okH = True
for u in H:
    c6 = [s for s, m in u.items() if m == 6][0]
    others = sorted(s for s, m in u.items() if m == 1)
    eps_ok = False
    for eps in (1, p - 1):
        roots = sorted(s for s in range(p) if s != c6 and pow((s - c6) % p, 5, p) == eps)
        if roots == others:
            eps_ok = True
    okH &= eps_ok
print("sec8: H-type shape (Z-c)^11-eps(Z-c)^6:", okH)
# Case h>=2: with [Z^7]=0, number of distinct roots exactly 6 -> types
T7 = Counter(typ(u) for u in f0 if polymul_roots(u)[7] == 0)
print("sec8 h>=2: types with C4=0:", dict(T7))
print("sec8 h>=2: 198=30h+10(9-h) solvable?", [h for h in range(2, 10) if 30 * h + 10 * (9 - h) == 198])
# h=0 energy
print("sec8 h=0: 6*24+3*16 =", 6 * 24 + 3 * 16)
# (5,2,2,1,1): C4 = [Z^7] nonsquare (scale invariant up to 4th powers)
T5 = [u for u in f0 if typ(u) == (5, 2, 2, 1, 1)]
print("sec8 h=0: #(5,2,2,1,1) local configs", len(T5), "C4 values:", sorted(set(polymul_roots(u)[7] for u in T5)),
      "all nonsquare:", all(polymul_roots(u)[7] not in SQ and polymul_roots(u)[7] != 0 for u in T5))
# quartic claim: nonzero binary quartic with >=3 distinct projective zeros => <=6 nonsquare values
pts = [(1, 0)] + [(x, 1) for x in range(p)]
def ev(cf, X, Y):
    return sum(cf[i] * pow(X, i, p) * pow(Y, 4 - i, p) for i in range(5)) % p
worst = 0
for cf in product(range(p), repeat=5):
    if not any(cf):
        continue
    vals = [ev(cf, X, Y) for X, Y in pts]
    if vals.count(0) >= 3:
        ns = sum(1 for v in vals if v != 0 and v not in SQ)
        worst = max(worst, ns)
print("sec8 h=0: max #nonsquare directions for quartic with >=3 zeros:", worst)
# h=1: energy of (7,1^5) at r=1 and total bound
print("sec8 h=1: K(7,1^5) =", 49 + 5 - 13, " bound", 41 + 7 * 21, "vs 206-4 =", 202)
# energy sums
for r in range(5):
    n = 22 + r
    print("energy sum r=%d: %d" % (r, n * n - 37 * n + 528))
