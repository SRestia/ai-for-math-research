# c1_local.py -- sanity tests of the local lemma (1) of gpt_theory_1.md, sec 2.
# Setting: P a point, Q-multiset (points != P) such that every line NOT through P contains >=2 of the Q's
# (counted with multiplicity). The proof of (1) only uses this. b := |Q|+1, k := b-24.
# Prediction: F^top = prod_Q (q0 X + q1 Y)  (coords with P=(0:0:1)) lies in I^2, I=(X^11,Y^11);
# equivalently with G = F^top / S (S = X^11 Y - X Y^11, needs every line through P to contain a Q),
# deg G = 11+k and c_i(G) = 0 for i in [k+1, 9] U [k+2, 10]  (= {k+1..10} for k<=8, empty for k>=9).
import random, itertools
p = 11
random.seed(12345)
def nrm(v):
    for x in v:
        if x % p:
            iv = pow(x, p - 2, p); return tuple((y * iv) % p for y in v)
PTS = sorted({nrm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
LINES = PTS  # dual
def on(P, L): return sum(a * b for a, b in zip(P, L)) % p == 0
LP = {L: [P for P in PTS if on(P, L)] for L in LINES}
assert len(PTS) == 133 and all(len(v) == 12 for v in LP.values())

def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
def to_origin(P):
    # matrix A (rows) with A P = (0,0,1) up to scalar, A invertible: choose random rows r0,r1 with r.P=0
    while True:
        r0 = [random.randrange(p) for _ in range(3)]; r1 = [random.randrange(p) for _ in range(3)]
        r2 = [random.randrange(p) for _ in range(3)]
        if sum(a*b for a, b in zip(r0, P)) % p or sum(a*b for a, b in zip(r1, P)) % p: continue
        M = [r0, r1, r2]
        if det(M) and sum(a*b for a, b in zip(r2, P)) % p: return M
def apply(M, Q): return tuple(sum(M[i][j]*Q[j] for j in range(3)) % p for i in range(3))
def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] = (c[i + j] + x * y) % p
    return c

def analyse(P, Qs):
    """returns (cond_ok, Ftop_in_I2, k, Gcoef or None, lines-through-P-all-covered)"""
    # condition: every line not through P has >=2 Q's (multiplicity)
    cnt = {L: 0 for L in LINES}
    for Q in Qs:
        for L in LINES:
            if on(Q, L): cnt[L] += 1
    cond = all(cnt[L] >= 2 for L in LINES if not on(P, L))
    M = to_origin(P)
    F = [1]  # coefficient index = X exponent, total degree = len-1 (homogeneous in X,Y)
    for Q in Qs:
        q = apply(M, Q)
        assert (q[0], q[1]) != (0, 0)
        F = pmul(F, [q[1], q[0]])     # q0 X + q1 Y : index 0 -> Y^1, index 1 -> X^1
    d = len(F) - 1
    inI2 = all(F[A] == 0 for A in range(d + 1) if A // 11 + (d - A) // 11 < 2)
    b = len(Qs) + 1; k = b - 24
    covered = all(cnt[L] >= 1 for L in LINES if on(P, L))
    G = None
    if covered:
        # divide F by S = X^11 Y - X Y^11 : S coefficient list index=X exp, deg 12: S[11]=1, S[1]=-1
        S = [0] * 13; S[11] = 1; S[1] = p - 1
        # polynomial division in X with Y homogeneous: treat as univariate in t=X/Y of degree d (dehomogenised, careful with Y factors)
        # easier: G = prod over lines through P of l^(m-1)
        mult = {}
        for Q in Qs:
            q = apply(M, Q); key = nrm((q[0], q[1], 0)); mult[key] = mult.get(key, 0) + 1
        G = [1]
        for key, m in mult.items():
            for _ in range(m - 1): G = pmul(G, [key[1], key[0]])
        assert len(mult) == 12
        # verify F = const * S * G
        SG = pmul(G, S)
        ratio = None; ok = len(SG) == len(F)
        for x, y in zip(SG, F):
            if x or y:
                if not x or not y: ok = False; break
                r = y * pow(x, p - 2, p) % p
                if ratio is None: ratio = r
                elif ratio != r: ok = False; break
        assert ok, 'F != c S G'
    return cond, inI2, k, G, covered

def pred_zero_idx(k): return sorted(set(range(k + 1, 10)) | set(range(k + 2, 11)))

def report(name, P, Qs, expect_cond=None):
    cond, inI2, k, G, cov = analyse(P, Qs)
    pz = pred_zero_idx(k)
    gz = None
    if G is not None:
        gz = [i for i in pz if G[i] != 0]
    line = '%-55s |Q|=%2d b=%2d k=%2d cond=%s F^top in I^2=%s  pred zero c_i %s nonzero among them: %s' % (name, len(Qs), len(Qs)+1, k, cond, inI2, pz, gz)
    print(line)
    return cond, inI2, gz

def line_through(A, B):
    for L in LINES:
        if on(A, L) and on(B, L): return L

bad = []
# ---------- (i) the triangle double blocking set (33 points) ----------
L1, L2, L3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
TRI = sorted(set(LP[L1]) | set(LP[L2]) | set(LP[L3]))
assert len(TRI) == 33 and all(sum(1 for Q in TRI if on(Q, L)) >= 2 for L in LINES)
print('== triangle, 33 points: k=9, predicted vanishing set is EMPTY (vacuous) ==')
for P in [(0, 0, 1), (0, 1, 2), (1, 0, 5)]:
    Qs = [Q for Q in TRI if Q != P]
    cond, inI2, gz = report('triangle P=%s' % (P,), P, Qs)
    if not (cond and inI2): bad.append('triangle')
    _, _, _, G, _ = analyse(P, Qs)
    print('    G coefficient c_10 =', G[10], '(nonzero at vertex shows the k<=8 pattern really stops at k=9)')
# ---------- (ii) random supersets of the triangle ----------
for it in range(5):
    extra = random.sample([Q for Q in PTS if Q not in TRI], random.randint(1, 4))
    B = TRI + extra; P = random.choice(B)
    cond, inI2, gz = report('triangle+%d random, P random' % len(extra), P, [Q for Q in B if Q != P])
    if not (cond and inI2): bad.append('superset')
# ---------- (iii) non-trivial positive multisets with |Q| <= 31 ----------
def is_blocking(T): return all(any(on(Q, L) for Q in T) for L in LINES)
sq = sorted({(x * x) % p for x in range(p)})  # includes 0
PT = sorted({nrm((0, 1, (-s) % p)) for s in sq} | {nrm(((-s) % p, 0, 1)) for s in sq} | {nrm((1, (-s) % p, 0)) for s in sq})
print('projective triangle size', len(PT), 'blocking', is_blocking(PT))
# Redei type: graph of f(x)=x^6 plus determined directions
def redei(f):
    aff = [(x, f(x) % p, 1) for x in range(p)]
    dirs = set()
    for (x1, y1, _), (x2, y2, _) in itertools.combinations(aff, 2):
        dirs.add(nrm((x2 - x1, y2 - y1, 0)))
    return sorted(set(map(nrm, aff)) | dirs)
RD = redei(lambda x: pow(x, 6, p))
print('Redei x^6 size', len(RD), 'blocking', is_blocking(RD))
def greedy_minimal_blocking():
    T = set(random.sample(PTS, 30))
    while not is_blocking(T): T.add(random.choice(PTS))
    for Q in random.sample(sorted(T), len(T)):
        if is_blocking(T - {Q}): T.remove(Q)
    return sorted(T)
small = []
for _ in range(60):
    T = greedy_minimal_blocking()
    if len(T) <= 19: small.append(T)
print('random minimal blocking sets of size <=19 found:', sorted(len(T) for T in small))
blockers = [('proj.triangle', PT), ('Redei x^6', RD)] + [('greedy%d' % i, T) for i, T in enumerate(small[:6])]
npos = 0
for name, T in blockers:
    for trial in range(4):
        # P outside T and outside a random line N with P not on N
        while True:
            P = random.choice(PTS)
            if P in T: continue
            N = random.choice([L for L in LINES if not on(P, L)])
            break
        Qs = list(LP[N]) + list(T)
        cond, inI2, gz = report('line + %s' % name, P, Qs)
        npos += 1
        if not (cond and inI2 and gz == []): bad.append('pos ' + name)
        # also (L'\P) + T where L' a line through P (covers lines not through P once)
        Lp = random.choice([L for L in LINES if on(P, L)])
        Qs2 = [Q for Q in LP[Lp] if Q != P] + list(T)
        cond, inI2, gz = report('(line thru P minus P) + %s' % name, P, Qs2)
        if not (cond and inI2 and (gz == [] or gz is None)): bad.append('pos2 ' + name)
# two lines not through P (k=1)
P = (0, 0, 1)
Ns = [L for L in LINES if not on(P, L)]
cond, inI2, gz = report('two lines not through P', P, LP[Ns[0]] + LP[Ns[5]])
if not (cond and inI2 and gz == []): bad.append('twolines')
# ---------- (iv) negative controls ----------
print('== negative controls (condition fails) ==')
negfail = 0; negtot = 0
for name, T in blockers:
    for trial in range(4):
        P = random.choice([X for X in PTS if X not in T])
        N = random.choice([L for L in LINES if not on(P, L)])
        Qs = list(LP[N]) + list(T)
        # drop one Q from T so that some line not through P is covered only once
        drop = random.choice(T); Qs.remove(drop)
        cond, inI2, gz = report('NEG line + %s minus 1 pt' % name, P, Qs)
        if not cond:
            negtot += 1
            if not inI2: negfail += 1
for it in range(20):
    Qs = random.sample(PTS, 30); P = random.choice([X for X in PTS if X not in Qs])
    cond, inI2, gz = report('NEG random 30-set', P, Qs)
    if not cond:
        negtot += 1
        if not inI2: negfail += 1
print('negative controls: condition violated in %d cases, F^top not in I^2 in %d of them' % (negtot, negfail))
print('positive cases run:', npos, ' failures:', bad if bad else 'none')
