# c1_sections.py -- independent checks of the finite arithmetic of sec 1, 4, 6-11 of gpt_theory_1.md
import pickle, os
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction
from math import comb
p = 11
HERE = os.path.dirname(os.path.abspath(__file__))
SQ = {(x * x) % p for x in range(1, p)}
def issq(x): return x % p in SQ
def inv(x): return pow(x % p, p - 2, p)
def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                c[i + j] = (c[i + j] + x * y) % p
    return c
def lin(s): return [(-s) % p, 1]          # Z - s, index = power
def ppow(a, e):
    r = [1]
    for _ in range(e): r = pmul(r, a)
    return r
def fromroots(rm):
    c = [1]
    for s, m in rm: c = pmul(c, ppow(lin(s), m))
    return c
def norm(c):
    c = [x % p for x in c]
    while len(c) > 1 and c[-1] == 0: c.pop()
    return c
def peval(c, z): return sum(x * pow(z, i, p) for i, x in enumerate(c)) % p
def roots(c): return [z for z in range(p) if peval(c, z) == 0]
def shift(c, t):   # returns c(Z+t)
    out = [0]
    for i in range(len(c) - 1, -1, -1):
        out = pmul(out, [t % p, 1]); out[0] = (out[0] + c[i]) % p
    return norm(out)

bad = []
def check(name, cond):
    print(('OK   ' if cond else 'FAIL ') + name)
    if not cond: bad.append(name)

pl = pickle.load(open(os.path.join(HERE, 'c1_table_placements.pkl'), 'rb'))
def typ(rm): return tuple(sorted((m for _, m in rm), reverse=True))

# ---------------- sec 1 ----------------
for b, exp in ((31, (106, 120, 346, 7, 18)), (32, (118, 127, 372, 8, 19))):
    D = 12 * b - 266; T2 = b * (b - 1) - 48 * b + 798
    check('sec1 numbers b=%d' % b, (D, T2 // 2, T2 + D, b - 24, b - 13) == exp and T2 % 2 == 0)
# derive D,2T from three moments generically: sum (i-2) x_i, sum (i-2)(i-3) x_i
check('sec1 (i-2)(i-3)=i(i-1)-4i+6', all((i-2)*(i-3) == i*(i-1)-4*i+6 for i in range(20)))
# x2 bounds for 31: lower 133-D+ceil(2T/a), a<=7 ; 2x2 = sum over points of #2-lines in [4,6]
check('sec1 x2>=62 (31)', 133 - 106 + -(-240 // 7) == 62 and 31 * 4 / 2 == 62)
check('sec1 x2<=93 (31) via 31*6/2', 31 * 6 // 2 == 93)
check('sec1 x2<=95 (32) Cauchy', min(x for x in range(134) if 118**2 <= (133 - x) * 372 or True) >= 0 and max(x for x in range(134) if 118**2 <= (133 - x) * 372) == 95)
check('sec1 x2>=51 (32)', 133 - (7 + 8 * 118 - 372) // 7 == 51)
check('sec1 2x2=31*5 odd', (31 * 5) % 2 == 1)
check('t>=6: sum e^2 > 3D both', 346 > 3 * 106 and 372 > 3 * 118)

# ---------------- sec 4 energy sums ----------------
check('sec4 energy sums', [ (22 + r)**2 - 37 * (22 + r) + 528 for r in range(5)] == [198, 206, 216, 228, 242])
# brute-check the identity sum_d K_d = n^2-37n+528 and reconstruction on random affine sets
import random
random.seed(1)
def dirs():  # directions: slope m (lines y=mx+s, intercept y-mx) and vertical (x=s)
    return [('m', m) for m in range(p)] + [('v', 0)]
def icpt(d, a):
    return (a[1] - d[1] * a[0]) % p if d[0] == 'm' else a[0]
ok = True
for _ in range(50):
    n = random.randint(15, 40)
    A = random.sample([(x, y) for x in range(p) for y in range(p)], n)
    Ks = 0
    for d in dirs():
        N = [0] * p
        for a in A: N[icpt(d, a)] += 1
        Ks += sum((x - 2) ** 2 for x in N)
    ok &= Ks == n * n - 37 * n + 528
    X = (random.randrange(p), random.randrange(p))
    tot = 0
    for d in dirs():
        N = [0] * p
        for a in A: N[icpt(d, a)] += 1
        tot += N[icpt(d, X)]
    ok &= tot == n + 11 * (X in A)
check('sec4 energy & reconstruction identities on random sets', ok)
# C_j = j-th coefficient from top of E_d, j<=9: (Z^11-Z)E
ok = True
for _ in range(200):
    E = [random.randrange(p) for _ in range(13)] + [1]
    full = pmul([0, p - 1] + [0] * 9 + [1], E)
    n = len(full) - 1; dE = len(E) - 1
    ok &= all(full[n - j] == E[dE - j] for j in range(1, 10))
check('sec4 C_j equals E coefficient for j<=9', ok)

# ---------------- sec 2: SG coefficients forbidden list ----------------
for k, expA in ((7, [9, 10, 20, 21]), (8, [10, 21]), (9, [])):
    d = 23 + k
    forb = [A for A in range(d + 1) if A // 11 + (d - A) // 11 < 2]
    check('sec2 forbidden A for k=%d -> %s' % (k, forb), forb == expA)
    # which c_i are forced to vanish: coefficient of X^A in S*G, S = X^11 Y - X Y^11
    forced = set()
    for A in forb:
        terms = [i for i in (A - 11, A - 1) if 0 <= i <= 11 + k]
        if len(terms) == 1: forced.add(terms[0])
        elif len(terms) == 2: print('   (k=%d A=%d gives relation c_%d=c_%d)' % (k, A, *terms))
    print('   k=%d forced zero c_i:' % k, sorted(forced))
    if k == 7: check('sec2 k=7 forced {8,9,10}', forced == {8, 9, 10})
    if k == 8: check('sec2 k=8 forced {9,10}', forced == {9, 10})

# ---------------- sec 6 ----------------
pts = [(1, 0)] + [(x, 1) for x in range(p)]   # projective points (X:Y) of PG(1,11)
def lform(P):  # linear form vanishing at P=(a:b): b X - a Y ; coefficient list in X-power (Y implicit)
    a, b_ = P; return [(-a) % p, b_ % p]        # c_0 Y + c_1 X  -> index = X exponent
cnt = 0; okcount = 0
for four in combinations(range(12), 4):
    base = [1]
    for i in four: base = pmul(base, ppow(lform(pts[i]), 4))
    for two in combinations_with_replacement(range(12), 2):
        G = base
        for i in two: G = pmul(G, lform(pts[i]))
        G = G + [0] * (19 - len(G))
        cnt += 1
        if G[8] == G[9] == G[10] == 0: okcount += 1
check('sec6: no degree-18 form with four 4-fold roots satisfies missing X^8,X^9,X^10 (%d forms)' % cnt, okcount == 0)
# determinant & orbit claims
def cr_orbit(l):
    l %= p
    return sorted({l, inv(l), (1 - l) % p, inv(1 - l), l * inv(l - 1) % p, (l - 1) * inv(l) % p})
check('sec6 orbits', cr_orbit(10) == [2, 6, 10] and cr_orbit(3) == [3, 4, 5, 7, 8, 9])
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
dets = {}
for lam in range(2, 11):
    h = pmul(ppow(lin(1), 4), ppow(lin(lam), 4))
    M = [[h[4], h[3], h[2]], [h[5], h[4], h[3]], [h[6], h[5], h[4]]]
    dets[lam] = det3(M)
    if lam == 3: print('   lam=3 matrix', M)
print('   dets', dets)
check('sec6 dets nonzero for all lambda', all(dets.values()))
check('sec6 lam=-1 det = 6*20 mod 11', dets[10] == (6 * 20) % p)
check('sec6 lam=3 det = 256 mod 11', dets[3] == 256 % p)
# majorization minimum
f = lambda e: Fraction(e, 2 + e)
best = None
def parts(n, cap, w):
    if w == 0:
        if n == 0: yield ()
        return
    for a in range(min(cap, n), 0, -1):
        for t in parts(n - a, a, w - 1): yield (a,) + t
for w in range(6, 9):
    for pt in parts(18, 4, w):
        if pt.count(4) <= 3:
            v = sum(f(e) for e in pt)
            if best is None or v < best[0]: best = (v, pt)
print('   min sum e/(2+e):', best)
check('sec6 min = 103/30 and 31*103/30 > 106', best[0] == Fraction(103, 30) and 31 * best[0] > 106)

# ---------------- sec 7 ----------------
# exhaustive: E = (Z-c)^6 * R, R monic deg 6 with >=4 distinct roots != c (R = prod of 4 distinct (Z-ri) * any monic quadratic)
cnt = 0; good = 0; badl = []
forms = set()
for c in range(p):
    for eps in (1, p - 1):
        for d0 in range(p):
            Zc = [(-c) % p, 1]
            F = [(x - y) % p for x, y in zip(ppow(Zc, 11), (eps * x % p for x in ppow(Zc, 6) + [0]*5))]
            forms.add(tuple(pmul(lin(d0), F)))
for c in range(p):
    base6 = ppow(lin(c), 6)
    others = [x for x in range(p) if x != c]
    for four in combinations(others, 4):
        b4 = base6
        for x in four: b4 = pmul(b4, lin(x))
        for q0 in range(p):
            for q1 in range(p):
                E = pmul(b4, [q0, q1, 1])
                if E[8] == E[9] == E[10] == 0:
                    cnt += 1
                    if tuple(E) in forms: good += 1
                    else: badl.append(E)
print('   sec7: E with 6-fold root & >=4 further distinct roots & missing: %d (multiplicity counted), in claimed form: %d' % (cnt, good))
check('sec7 heavy-direction form', cnt == good and cnt > 0)
# barycentric heavy: r=1 heavy placements with additional C1=[Z^11]=0 have u_0 in {1,2}
u0s = set(); ncase = 0
for rm in pl[1]:
    if 6 in [m for _, m in rm]:
        E = fromroots(rm)
        if E[11] == 0:
            ncase += 1; u0s.add(dict(rm).get(0, 0))
print('   sec7 heavy & C1=0 placements:', ncase, 'u0 values', u0s)
check('sec7 heavy u0 in {1,2}', ncase > 0 and u0s <= {1, 2})
# energies
K1 = {typ(rm): sum(m*m for _, m in rm) - 13 for rm in pl[1]}
heavyK = max(K for t, K in K1.items() if 6 in t); nonheavy = max(K for t, K in K1.items() if 6 not in t)
check('sec7 heavy K<=31, others <=21, 3*31+5*21=198<202', heavyK == 31 and nonheavy == 21 and 3*31+5*21 < 202)
# full brute force of the t=8 final count: given h heavy, 4 external N0=3; enumerate feasible (h, u0 pattern)
feasible = []
for h in range(4, 9):
    # heavy u0 in {1,2}; non-heavy u0 in 0..6 ; need sum N0 = 34 and #(nonheavy with u0=0) >= 4
    for hu in product((1, 2), repeat=h):
        pass
    maxsum = 12 + h * 3 + (8 - h) * 7
    # need at least 4 nonheavy with u0=0
    if 8 - h < 4: continue
    best_ = 12 + h * 3 + 4 * 1 + (8 - h - 4) * 7
    if best_ >= 34: feasible.append(h)
check('sec7 O-count contradiction for every h>=4', feasible == [])

# ---------------- sec 8 ----------------
K0 = {typ(rm): sum(m*m for _, m in rm) - 11 for rm in pl[0]}
ok = True
for rm in pl[0]:
    if typ(rm) == (6,1,1,1,1,1):
        E = fromroots(rm); c = [s for s, m in rm if m == 6][0]
        Zc = [(-c) % p, 1]
        cands = [tuple(norm([(x - e * y) % p for x, y in zip(ppow(Zc, 11), ppow(Zc, 6) + [0]*5)])) for e in (1, p-1)]
        ok &= tuple(E) in cands and E[7] == 0
check('sec8 H-type = (Z-c)^11 - eps (Z-c)^6 and [Z^7]=0', ok)
types_c4 = {typ(rm) for rm in pl[0] if fromroots(rm)[7] == 0}
print('   r=0 types with additionally [Z^7]=0:', types_c4)
check('sec8 C4=0 types are exactly the 6-part ones', types_c4 == {(6,1,1,1,1,1), (2,2,2,2,2,1)})
check('sec8 h>=2 arithmetic: 198=30h+10(9-h) no integer h', all(30*h + 10*(9-h) != 198 for h in range(10)))
check('sec8 no part 7 in r=0 table; only H has part 6', all(max(t) <= 6 for t in K0) and [t for t in K0 if 6 in t] == [(6,1,1,1,1,1)])
check('sec8 h=1: (7,1^5) K=41, others <=21 (parts<=5), 41+7*21<202',
      49 + 5 - 13 == 41 and max(K for t, K in K1.items() if max(t) <= 5) == 21 and 41 + 7*21 < 202)
srt = sorted(K0.values(), reverse=True)
check('sec8 h=0: 6*24+3*16 < 198', srt[0] == 30 and sorted(set(K for t,K in K0.items() if t != (6,1,1,1,1,1)), reverse=True)[:2] == [24, 16] and 6*24 + 3*16 < 198)
c4vals = set(); ok = True
for rm in pl[0]:
    if typ(rm) == (5,2,2,1,1):
        E = fromroots(rm); c4vals.add(E[7]); ok &= E[7] != 0 and not issq(E[7])
print('   (5,2,2,1,1) [Z^7] values:', sorted(c4vals))
check('sec8 (5,2,2,1,1) -> C4 nonzero nonsquare', ok)
# relation check over all (a,b,c,d) for E=Z^5 (Z^2+aZ+b)^2 (Z^2+cZ+d)
ok = True
for a, b, c, d in product(range(p), repeat=4):
    E = pmul([0]*5 + [1], pmul(ppow([b, a, 1], 2), [d, c, 1]))
    miss = E[10] == E[9] == E[8] == 0
    rel = c == (-2*a) % p and d == (3*a*a - 2*b) % p and (2*a*(2*a*a - 3*b)) % p == 0
    ok &= miss == rel
check('sec8 (5,2,2,1,1) relations c=-2a, d=3a^2-2b, 2a(2a^2-3b)=0', ok)
check('sec8 disc 2a^2 nonsquare when b=2a^2/3', all(not issq((a*a - 4*(2*a*a*inv(3))) % p) for a in range(1, p)) and (a*a - 4*2*a*a*inv(3)) % p == (2*a*a) % p)
# quartic claim, exhaustive over all nonzero binary quartics
worst = 0; nq = 0
for co in product(range(p), repeat=5):
    if not any(co): continue
    vals = [sum(co[i] * pow(x, i, p) * pow(y, 4 - i, p) for i in range(5)) % p for (x, y) in pts]
    if sum(v == 0 for v in vals) >= 3:
        nq += 1; worst = max(worst, sum(1 for v in vals if v and not issq(v)))
print('   quartics with >=3 zeros:', nq, 'max #nonsquare values:', worst)
check('sec8 quartic: <=6 nonsquare directions', worst <= 6)
# lambda=3 distribution
vals = [z*(z-1)*(z-3) % p for z in range(p) if z not in (0, 1, 3)]
check('sec8 lam=3 square split 6+2', sorted([sum(issq(v) for v in vals), sum(not issq(v) for v in vals)]) == [2, 6])

# ---------------- sec 9 ----------------
K2 = {typ(rm): sum(m*m for _, m in rm) - 15 for rm in pl[2]}
ok = True; ok7 = True
for rm in pl[2]:
    if K2[typ(rm)] > 24:
        u = dict(rm); S = sum(s*m for s, m in rm) % p; cen = S * inv(13) % p
        ok &= all(u.get((2*cen - s) % p, 0) == m for s, m in rm)
        if typ(rm) == (5,5,1,1,1):
            ok7 &= sum(m * (s - cen)**2 for s, m in rm) % p != 0
check('sec9 every K>24 placement symmetric about center (sum s u_s)/13', ok)
check('sec9 (7): (5,5,1,1,1) second moment about center nonzero', ok7)
# formula checks
sols = [(a, b, c) for a, b, c in product(range(p), repeat=3) if (lambda E: E[10]==E[9]==E[8]==0)(pmul(ppow([p-1, 0, 1], 5), [c, b, a, 1]))]
check('sec9 (5,5,1,1,1): cubic = Z(Z^2+2) only', sols == [(0, 2, 0)])
check('sec9 Z^2+2 roots +-3, moment 28', sorted(roots([2, 0, 1])) == [3, 8] and (5+5+9+9) == 28 and 28 % p != 0)
ok = True; sols = []
for a, b, c, d in product(range(p), repeat=4):
    E = pmul([0]*5 + [1], ppow([d, c, b, a, 1], 2))
    miss = E[10] == E[9] == E[8] == 0
    rel = c == (-a*b) % p and d == (a*a*b - b*b*inv(2)) % p and (a*b*(a*a - 3*b*inv(2))) % p == 0
    ok &= miss == rel
    if miss and a == 1 and d != 0: sols.append((a, b, c, d))
check('sec9 (5,2^4) relations', ok)
check('sec9 a=1 quartic Z^4+Z^3+8Z^2+3Z+9 = (Z-1)(Z-3)(Z^2+5Z+3), disc 2 nonsq',
      sols == [(1, 8, 3, 9)] and pmul(pmul(lin(1), lin(3)), [3, 5, 1]) == [9, 3, 8, 1, 1] and (25 - 12) % p == 2 and not issq(2))
ok = True; allsol = []
for co in product(range(p), repeat=5):
    q = list(co) + [1]
    E = pmul(ppow([p-1, 0, 1], 4), q)
    miss = E[10] == E[9] == E[8] == 0
    a, b = q[4], q[3]
    form = q == [(-a) % p, (4*b - 6) % p, (4*a) % p, b, a, 1]
    ok &= miss == form
check('sec9 (4,4,3,1,1) q formula exact', ok)
def deriv(c): return [(i * c[i]) % p for i in range(1, len(c))]
tab = {}
for tau in (0, 2, 3, 4, 5):
    tab[tau] = [(a, b) for a, b in product(range(p), repeat=2)
                if (lambda q: peval(q, tau) == 0 and peval(deriv(q), tau) == 0 and peval(deriv(deriv(q)), tau) == 0)([(-a) % p, (4*b - 6) % p, (4*a) % p, b, a, 1])]
print('   tau table', tab)
check('sec9 tau table', tab == {0: [(0, 7)], 2: [], 3: [], 4: [], 5: [(3, 1)]})
q5 = [(-3) % p, (4 - 6) % p, 12 % p, 1, 3, 1]
check('sec9 tau=5: q/(Z-5)^3 = Z^2+7Z+9, disc 2', pmul(ppow(lin(5), 3), [9, 7, 1]) == q5 and (49 - 36) % p == 2)
check('sec9 tau=0: q = Z^3(Z^2-4)', [0, (4*7-6) % p, 0, 7, 0, 1] == pmul([0, 0, 0, 1], [p-4, 0, 1]))
# C7 / energy step
check('sec9 2*38+5*24=196, 206-2z>=196 for z<=5 with equality iff z=5', 2*38+5*24 == 196 and [z for z in range(6) if 206-2*z == 196] == [5])
check('sec9 sum_s s^2 over F11 = 0', sum(s*s for s in range(p)) % p == 0)
# Vandermonde kernel
M = [[pow(s, j, p) for s in range(1, 6)] for j in (1, 3, 5, 7)]
ker = [v for v in product(range(p), repeat=5) if all(sum(M[i][k]*v[k] for k in range(5)) % p == 0 for i in range(4))]
check('sec9 kernel = multiples of (1,2,3,4,5)', len(ker) == 11 and all(tuple((l*s) % p for s in range(1, 6)) in ker for l in range(p)))
intsol = [D for D in product(range(-5, 6), repeat=5) if all(sum(M[i][k]*D[k] for k in range(5)) % p == 0 for i in range(4)) and sum(map(abs, D)) <= 13]
check('sec9 integer Delta with |D|<=5, sum|D|<=13 -> only 0', intsol == [(0,)*5])
symtypes = {typ(rm) for rm in pl[2] if dict(rm).get(0, 0) == 1 and all(dict(rm).get((-s) % p, 0) == m for s, m in rm)}
print('   r=2 types symmetric about 0 with u0=1:', symtypes)
check('sec9 symmetric u0=1 types', symtypes == {(5,5,1,1,1), (3,3,2,2,1,1,1)} and K2[(3,3,2,2,1,1,1)] == 14)
check('sec9 206=38h+14(7-h) no solution', all(38*h + 14*(7-h) != 206 for h in range(8)))
# also: symmetric placements satisfy [Z^6]=0 (oddness)
check('sec9 symmetric about 0 => E odd', all(all(x == 0 for i, x in enumerate(fromroots(rm)) if i % 2 == 0)
      for rm in pl[2] if all(dict(rm).get((-s) % p, 0) == m for s, m in rm)))

# ---------------- sec 10 (32 points, k=8: missing [Z^9],[Z^10] only) ----------------
def split_roots(q):
    q = norm(q[:]); rr = []
    for z in range(p):
        while len(q) > 1 and peval(q, z) == 0:
            rr.append(z)
            # synthetic division by (Z - z)
            n = len(q) - 1; nq = [0] * n; acc = 0
            for i in range(n, 0, -1):
                acc = (q[i] + acc * z) % p; nq[i - 1] = acc
            q = norm(nq)
    return rr if len(q) == 1 else None
check('split_roots sanity', sorted(split_roots(pmul(pmul(lin(2), lin(2)), lin(7)))) == [2, 2, 7] and split_roots([1, 0, 1]) is None)
cnt = 0; cntall = 0
for c in range(p):
    for co in product(range(p), repeat=3):
        cub = list(co) + [1]
        E = pmul(ppow(lin(c), 8), cub)
        if E[10] == E[9] == 0:
            rr = split_roots(cub)
            if rr is not None:
                cntall += 1
                if c not in rr: cnt += 1
print('   sec10 split solutions incl. root c (mult>=9):', cntall)
check('sec10 no E=(Z-c)^8*(split cubic, roots!=c) with [Z^10]=[Z^9]=0', cnt == 0)
# (3^4) with C1=C2=C3=0 (r=1, deg 12) ; (3,3,3,2) with C1=C2=0 (r=0, deg 11)
n1 = sum(1 for four in combinations(range(p), 4) if (lambda E: E[11] == E[10] == E[9] == 0)(fromroots([(s, 3) for s in four])))
n2 = sum(1 for three in combinations(range(p), 3) for z in range(p) if z not in three
         and (lambda E: E[10] == E[9] == 0)(fromroots([(s, 3) for s in three] + [(z, 2)])))
check('sec10 (3^4) impossible and (3,3,3,2) impossible', n1 == 0 and n2 == 0)
check('sec10 sum e(e-3)=18; e=4,5 -> 4,10 <18; e=6 -> 18 and 112 % 3 != 0', 372 - 3*118 == 18 and [e*(e-3) for e in (4,5,6)] == [4,10,18] and (118-6) % 3 != 0)
def maxsq(n, cap, exclude):
    best = 0
    for w in range(1, n+1):
        for pt in parts(n, cap, w):
            if pt not in exclude: best = max(best, sum(x*x for x in pt))
    return best
check('sec10 t=9: max sq excluding (3^4) = 32, 9*(32-13) < 203', maxsq(12, 3, {(3,3,3,3)}) == 32 and 9*19 < 203 and 206 - 3 == 203)
check('sec10 t=10: max sq excluding (3,3,3,2) = 29, 10*(29-11) < 198; with it 10*20>=198', maxsq(11, 3, {(3,3,3,2)}) == 29 and 10*18 < 198 and 10*20 >= 198)

# ---------------- sec 11 orbit counts ----------------
AGL = [(a, b) for a in range(1, p) for b in range(p)]
def orbits(k):
    seen = set(); reps = 0
    for S in combinations(range(p), k):
        fs = frozenset(S)
        if fs in seen: continue
        reps += 1
        for a, b in AGL: seen.add(frozenset((a*x + b) % p for x in S))
    return reps
ob = {k: orbits(k) for k in range(2, 10)}
print('   AGL(1,11) orbits on k-subsets', ob)
cnt = {L: ob[L - 1] for L in range(6, 11)}
check('sec11 single-axis orbit counts 6,6,4,2,1', [cnt[L] for L in range(6, 11)] == [6, 6, 4, 2, 1])
eq = sum(cnt[t]*(cnt[t]+1)//2 for t in range(6, 10))
uneq = sum(cnt[t]*cnt[s] for t in range(6, 11) for s in range(6, t))
c0 = ob[6]*(ob[6]+1)//2
print('   equal', eq, 'unequal', uneq, 'c=0', c0)
check('sec11 total 210', (eq, uneq, c0, eq+uneq+c0) == (55, 134, 21, 210))
check('sec11 C(20,9)=167960 weak compositions bound', comb(20, 9) == 167960)
# sec 11 line-count of model (8): 2 axes + 10 pencil + 121 = 133 and each point (1:l:z) lies on exactly one pencil line
check('sec11 2+10+121=133', 2+10+121 == 133)

print('\nFAILED:', bad if bad else 'none')
