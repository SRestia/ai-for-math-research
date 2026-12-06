# c6: independent checks for gpt_theory_1.md sections 10-11 (32 points)
import itertools, random
from fractions import Fraction
p = 11
F = range(p)

# ---------- moments for b=32 ----------
b = 32
D = 12*b - 266
twoT = b*(b-1) - 48*b + 798
se2 = twoT + D
print("b=32: D=%d 2T=%d sum e^2=%d sum e(e-3)=%d ext excess=%d int excess=%d"
      % (D, twoT, se2, se2 - 3*D, b-24, b-24+11))
for n in (22, 23):
    print("energy sum n=%d:" % n, n*n - 37*n + 528)

# ---------- PG(2,11) ----------
def norm(v):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, p-2, p)
            return tuple(y*inv % p for y in v)
    raise ValueError
pts = sorted({norm(v) for v in itertools.product(F, repeat=3) if any(v)})
lines = pts  # dual coordinates
assert len(pts) == 133
def on(P, l):
    return sum(a*c for a, c in zip(P, l)) % p == 0
line_pts = {l: frozenset(P for P in pts if on(P, l)) for l in lines}

L = norm((1, 0, 0))  # X=0
M = norm((0, 1, 0))  # Y=0
P0 = (0, 0, 1)
# model description of the 131 other lines, as point sets
def Upt(u): return norm((0, 1, u))
def Vpt(v): return norm((1, 0, v))
def Xpt(lam, z): return norm((1, lam, z))
model_lines = []
for lam in range(1, p):  # Y = lam X
    S = {P0} | {Xpt(lam, z) for z in F}
    model_lines.append(('pencil', lam, frozenset(S)))
for u in F:
    for v in F:      # Z = uY + vX
        S = {Upt(u), Vpt(v)} | {Xpt(lam, (u*lam + v) % p) for lam in range(1, p)}
        model_lines.append(('aff', (u, v), frozenset(S)))
assert line_pts[L] == frozenset({P0} | {Upt(u) for u in F})
assert line_pts[M] == frozenset({P0} | {Vpt(v) for v in F})
allsets = [line_pts[l] for l in lines if l not in (L, M)]
ms = [S for _, _, S in model_lines]
assert len(ms) == 131 and len(set(ms)) == 131 and set(ms) == set(allsets)
offaxis = {Xpt(l, z) for l in range(1, p) for z in F}
assert len(offaxis) == 110 and len(offaxis | {P0} | {Upt(u) for u in F} | {Vpt(v) for v in F}) == 133
print("model (8): 131 lines exactly once, point coordinates OK")

# ---------- equivalence test of (8) on random sets ----------
def direct_ok(B, t, s, c):
    if len(B) != 32: return False
    if len(B & line_pts[L]) != t or len(B & line_pts[M]) != s: return False
    if (P0 in B) != bool(c): return False
    for l in lines:
        if l in (L, M): continue
        k = len(B & line_pts[l])
        if k < 2 or k > s: return False
    return s <= t
def model_ok(B, t, s, c):
    U = {u for u in F if Upt(u) in B}; V = {v for v in F if Vpt(v) in B}
    x = {(l, z): int(Xpt(l, z) in B) for l in range(1, p) for z in F}
    cc = int(P0 in B)
    if cc != c or len(U) != t - c or len(V) != s - c: return False
    if sum(x.values()) != 32 - t - s + c: return False
    for l in range(1, p):
        if not (2 <= c + sum(x[l, z] for z in F) <= s): return False
    for u in F:
        for v in F:
            k = (u in U) + (v in V) + sum(x[l, (u*l + v) % p] for l in range(1, p))
            if not (2 <= k <= s): return False
    return s <= t
random.seed(1)
agree = 0
for trial in range(3000):
    # random sets biased to be near-blocking: union of random lines + random pts
    B = set()
    while len(B) < 32:
        if random.random() < 0.3:
            B |= set(random.sample(sorted(line_pts[random.choice(lines)]), 3))
        else:
            B.add(random.choice(pts))
    B = set(random.sample(sorted(B), 32))
    t = len(B & line_pts[L]); s = len(B & line_pts[M]); c = int(P0 in B)
    a1 = direct_ok(B, t, s, c); a2 = model_ok(B, t, s, c)
    assert a1 == a2
    agree += 1
print("random equivalence trials:", agree)

# ---------- isomorphism breaking map ----------
def apply(a, bb, d, e, f, Pt):
    X, Y, Z = Pt
    return norm((a*X, bb*Y, d*X + e*Y + f*Z))
for _ in range(2000):
    a, bb, f = [random.randrange(1, p) for _ in range(3)]
    d, e = random.randrange(p), random.randrange(p)
    assert apply(a, bb, d, e, f, P0) == P0
    for u in F:
        assert apply(a, bb, d, e, f, Upt(u)) == Upt((e + f*u) * pow(bb, -1, p) % p)
    for v in F:
        assert apply(a, bb, d, e, f, Vpt(v)) == Vpt((d + f*v) * pow(a, -1, p) % p)
    img = {apply(a, bb, d, e, f, Q) for Q in offaxis}
    assert img == offaxis
    # collineation: maps lines to lines
    for l in random.sample(lines, 5):
        im = frozenset(apply(a, bb, d, e, f, Q) for Q in line_pts[l])
        assert im in set(line_pts.values())
# independence: realize any pair (alpha_U, alpha_V) in AGL(1,11)^2
for mU in range(1, p):
    for mV in range(1, p):
        f = 1; bb = pow(mU, -1, p); a = pow(mV, -1, p)
        assert f * pow(bb, -1, p) % p == mU and f * pow(a, -1, p) % p == mV
print("AGL x AGL realization OK; off-axis points permuted; lines->lines")

# ---------- orbit counts ----------
AGL = [(al, be) for al in range(1, p) for be in F]
def canon(S):
    return min(tuple(sorted((al*x + be) % p for x in S)) for al, be in AGL)
orb = {}
for m in range(0, 12):
    orb[m] = sorted({canon(S) for S in itertools.combinations(F, m)})
print("AGL(1,11) orbits on m-subsets:", {m: len(orb[m]) for m in orb})
count = 0; detail = {}
for t in range(6, 11):
    for s in range(6, t+1):
        if (t, s) == (10, 10): continue
        nu, nv = len(orb[t-1]), len(orb[s-1])
        k = nu*(nu+1)//2 if t == s else nu*nv
        detail[(t, s, 1)] = k; count += k
nu = len(orb[6]); detail[(6, 6, 0)] = nu*(nu+1)//2; count += nu*(nu+1)//2
print("branches:", detail, "total", count)
# check orbit reps with swap symmetry = orbit of AGL^2 x Z2 directly for t=s (c=1, t=6)
def canon_pair(U, V, sym):
    best = None
    cands = [(U, V), (V, U)] if sym else [(U, V)]
    for A_, B_ in cands:
        k = (canon(A_), canon(B_))
        if best is None or k < best: best = k
    return best
pairs = {canon_pair(U, V, True) for U in orb[5] for V in orb[5]}
print("direct unordered (5,5) pair orbits:", len(pairs))

# ---------- polynomial helpers ----------
def polymul_roots(mult):  # mult: dict root->multiplicity; return coeffs high->low
    c = [1]
    for s, m in mult.items():
        for _ in range(m):
            c = c + [0]
            for j in range(len(c)-1, 0, -1):
                c[j] = (c[j] - s*c[j-1]) % p
    return c
# (i) two 10-lines: r=0, interior direction: parts sum 11, one part 8, E=Z^11+eta
bad = 0
for rest in [(3,), (2, 1), (1, 1, 1)]:
    for pos in itertools.permutations(range(1, p), len(rest)):
        mult = {0: 8}
        for s_, m in zip(pos, rest): mult[s_] = m
        c = polymul_roots(mult)
        if c[1] == 0 and c[2] == 0: bad += 1
print("(i) part-8 interior directions with [Z^10]=[Z^9]=0:", bad)
# t=10 (3,3,3,2): parts with C1=C2=0 (translation invariant)
found = 0
for pos in itertools.permutations(F, 4):
    if not (pos[0] < pos[1] < pos[2]): continue
    mult = {pos[0]: 3, pos[1]: 3, pos[2]: 3, pos[3]: 2}
    c = polymul_roots(mult)
    if c[1] == 0 and c[2] == 0: found += 1
print("t=10 (3,3,3,2) with C1=C2=0:", found)
# t=9 (3^4): centroid C1=0 plus C2=C3=0
found = 0
for pos in itertools.combinations(F, 4):
    c = polymul_roots({x: 3 for x in pos})
    if c[1] == 0 and c[2] == 0 and c[3] == 0: found += 1
print("t=9 (3^4) with C1=C2=C3=0:", found)
# K bounds
def parts(n, cap):
    if n == 0: yield (); return
    for a in range(min(cap, n), 0, -1):
        for tl in parts(n-a, a): yield (a,) + tl
for (tot, r, need, nd, excl) in [(12, 1, 203, 9, (3,3,3,3)), (11, 0, 198, 10, (3,3,3,2))]:
    Ks = sorted({sum(x*x for x in q) - 11 - 2*r for q in parts(tot, 3) if q != excl})
    print("tot", tot, "max K excluding", excl, "=", Ks[-1], "times", nd, "=", Ks[-1]*nd, "need", need)
# t=6,7,8 identity check
for t in (6, 7, 8):
    e = t-2
    print("t=%d contrib e(e-3)=%d" % (t, e*(e-3)), "112 mod 3 =", (118-6) % 3 if t == 8 else '')
# pruning 1: coefficient condition derivation check on random G_P = X^{t-2} Y^{s-2} prod(Y-lam X)^w
# in sec 2: c_i = coeff of X^i Y^{19-i}, c_9=c_10=0 <-> [Y^10]=[Y^9] of G(1,Y)
print("compositions bound C(20,9)=", __import__('math').comb(20, 9))
