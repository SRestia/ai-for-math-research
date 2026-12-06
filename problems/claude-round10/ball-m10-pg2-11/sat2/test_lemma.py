# -*- coding: utf-8 -*-
"""
Re-derivation and test of the local lemma (1), k = 8, in the coordinates of the model.

A. pencil coordinates of prune.pencil are projective coordinates on each pencil.
B. bookkeeping: which monomials of degree 31 are outside I^2=(X^11,Y^11)^2 and which
   coefficients of G they correspond to in S*G  (S = X^11 Y - X Y^11).
C. definition-level check on point multisets B of size 32 with a point D of multiplicity 1:
     move D to (0:0:1), F(X,Y) = prod_{Q in B - D} (q0 X + q1 Y + q2)  (mod 11),
     pred_def  := top-degree part of F has zero coefficient at X^10Y^21 and X^21Y^10
     pred_model:= prune.local_ok(excess vector at D in the model's pencil coordinates)
   C1. REAL double blocking multisets (every line has weight >= 2):
         two lines + 8 random points;  line + projective triangle + 2 random points.
       premise checked (F, F_X, F_Y vanish at all 121 affine points), then
       pred_def must be True (this is the lemma) and pred_model must be True.
   C2. random multisets with every line through D of weight >= 2 (not blocking):
       pred_def == pred_model must hold in every trial (both truth values occur).
D. table generator == brute force of the predicate.
"""
import sys, os, random, itertools, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prune as PR
import model
from model import Q, F, NZ, normalise, IND_LINES, POINTS

rng = random.Random(20261206)


def line_coeff(name):
    if name[0] == "L":
        return (1, 0, 0)
    if name[0] == "M":
        return (0, 1, 0)
    if name[0] == "pencil":
        return normalise((name[1], -1, 0))
    return normalise((name[2], name[1], -1))


# ---------------------------------------------------------------- A
def test_A():
    for p in POINTS:
        pen = PR.pencil(p)
        assert len(pen) == 12 and len({nm for _, nm in pen}) == 12
        pos = dict(pen)
        for _, nm in pen:                                   # all 12 lines pass through p
            assert p in PR.LINE_PTS[nm]
            co = line_coeff(nm)
            assert sum(a * b for a, b in zip(co, p)) % Q == 0
            assert IND_LINES[co] == PR.LINE_PTS[nm]
        Bv = line_coeff(pos[PR.INF])
        Av = line_coeff(pos[0])
        # find mu with  A + 1*mu*B  proportional to co(1); then check all tau
        mus = [mu for mu in NZ if normalise(tuple(a + mu * b for a, b in zip(Av, Bv))) == line_coeff(pos[1])]
        assert len(mus) == 1, p
        mu = mus[0]
        for tau in F:
            assert normalise(tuple(a + tau * mu * b for a, b in zip(Av, Bv))) == line_coeff(pos[tau]), (p, tau)
    print("A  pencil coordinates: for all 133 points, line(tau) = A + tau*mu*B, line(inf) = B   OK")


# ---------------------------------------------------------------- B
def test_B():
    deg = 31
    bad = [A for A in range(deg + 1) if A // 11 + (deg - A) // 11 <= 1]
    # S*G, G = sum_{i=0..19} c_i X^i Y^(19-i):  X^11 Y * c_i X^i Y^(19-i) -> X-exp i+11 ; -X Y^11 * ... -> i+1
    desc = {}
    for A in bad:
        terms = []
        if 0 <= A - 11 <= 19:
            terms.append("+c_%d" % (A - 11))
        if 0 <= A - 1 <= 19:
            terms.append("-c_%d" % (A - 1))
        desc[A] = " ".join(terms)
    print("B  degree-31 monomials X^A Y^(31-A) outside I^2: A in", bad, "; coefficient of S*G there:", desc)
    assert bad == [10, 21] and desc == {10: "-c_9", 21: "+c_10"}


# ---------------------------------------------------------------- C helpers
def inv3(Mx):
    a, b, c = Mx[0]; d, e, f = Mx[1]; g, h, i = Mx[2]
    det = (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % Q
    assert det
    di = pow(det, Q - 2, Q)
    adj = [[(e * i - f * h), -(b * i - c * h), (b * f - c * e)],
           [-(d * i - f * g), (a * i - c * g), -(a * f - c * d)],
           [(d * h - e * g), -(a * h - b * g), (a * e - b * d)]]
    return [[(x * di) % Q for x in row] for row in adj]


def matvec(Mx, v):
    return tuple(sum(Mx[r][k] * v[k] for k in range(3)) % Q for r in range(3))


def to_origin(D):
    """random invertible A with A*D = (0,0,1)."""
    while True:
        C = [[rng.randrange(Q) for _ in range(3)] for _ in range(3)]
        for r in range(3):
            C[r][2] = D[r]
        try:
            Ai = inv3(C)
        except AssertionError:
            continue
        assert matvec(Ai, D) == (0, 0, 1)
        return Ai


def bipoly_mul_lin(Fp, q0, q1, q2):
    """Fp: dict (i,j)->coeff of X^i Y^j.  multiply by q0 X + q1 Y + q2."""
    out = collections.defaultdict(int)
    for (i, j), a in Fp.items():
        if q0:
            out[(i + 1, j)] = (out[(i + 1, j)] + a * q0) % Q
        if q1:
            out[(i, j + 1)] = (out[(i, j + 1)] + a * q1) % Q
        if q2:
            out[(i, j)] = (out[(i, j)] + a * q2) % Q
    return {k: v for k, v in out.items() if v}


def F_poly(Bm, D):
    """Bm: Counter of normalised points; D with multiplicity 1.  returns F in coordinates with D=(0:0:1)."""
    Ai = to_origin(D)
    Fp = {(0, 0): 1}
    for p, mult in Bm.items():
        k = mult - (1 if p == D else 0)
        q = matvec(Ai, p)
        for _ in range(k):
            Fp = bipoly_mul_lin(Fp, *q)
    return Fp


def pred_def(Fp):
    deg = max(i + j for (i, j) in Fp)
    top = {i: v for (i, j), v in Fp.items() if i + j == deg}
    assert deg == 31
    gap = (top.get(10, 0), top.get(21, 0))
    in_I2 = all(A // 11 + (deg - A) // 11 >= 2 for A in top)
    assert in_I2 == (gap == (0, 0))
    return gap == (0, 0)


def vanishes_twice(Fp):
    """F, F_X, F_Y vanish at all 121 affine points."""
    FX = collections.defaultdict(int); FY = collections.defaultdict(int)
    for (i, j), a in Fp.items():
        if i:
            FX[(i - 1, j)] = (FX[(i - 1, j)] + i * a) % Q
        if j:
            FY[(i, j - 1)] = (FY[(i, j - 1)] + j * a) % Q
    pw = [[pow(x, k, Q) for k in range(40)] for x in F]
    for G in (Fp, FX, FY):
        for x in F:
            for y in F:
                if sum(a * pw[x][i] * pw[y][j] for (i, j), a in G.items()) % Q:
                    return False
    return True


def weights(Bm):
    return {co: sum(Bm.get(p, 0) for p in s) for co, s in IND_LINES.items()}


def excess_at(Bm, D):
    w = weights(Bm)
    e = {}
    for pos, nm in PR.pencil(D):
        e[pos] = w[line_coeff(nm)] - 2
    return e


def pred_model(Bm, D):
    return PR.local_ok(excess_at(Bm, D))


# ---------------------------------------------------------------- C1
def rand_point():
    return rng.choice(POINTS)


def two_lines_plus8():
    l1, l2 = rng.sample(sorted(IND_LINES), 2)
    Bm = collections.Counter()
    for p in IND_LINES[l1]:
        Bm[p] += 1
    for p in IND_LINES[l2]:
        Bm[p] += 1
    for _ in range(8):
        Bm[rand_point()] += 1
    return Bm


def proj_triangle():
    sq = sorted({(x * x) % Q for x in F})                  # squares incl. 0
    pts = set()
    for s in sq:
        pts.add(normalise((0, 1, -s))); pts.add(normalise((-s, 0, 1))); pts.add(normalise((1, -s, 0)))
    assert len(pts) == 18
    assert all(len(pts & l) >= 1 for l in IND_LINES.values())
    return pts


def line_plus_triangle_plus2():
    T = proj_triangle()
    Ai = None
    while Ai is None:                                       # random collineation
        C = [[rng.randrange(Q) for _ in range(3)] for _ in range(3)]
        try:
            inv3(C); Ai = C
        except AssertionError:
            pass
    Bm = collections.Counter(normalise(matvec(Ai, p)) for p in T)
    for p in IND_LINES[rng.choice(sorted(IND_LINES))]:
        Bm[p] += 1
    for _ in range(2):
        Bm[rand_point()] += 1
    return Bm


def test_C1(nconf=12):
    stats = collections.Counter()
    for gen in (two_lines_plus8, line_plus_triangle_plus2):
        for _ in range(nconf):
            Bm = gen()
            assert sum(Bm.values()) == 32
            w = weights(Bm)
            assert min(w.values()) >= 2                     # real double blocking multiset
            singles = [p for p, k in Bm.items() if k == 1]
            first = True
            for D in singles:
                e = excess_at(Bm, D)
                assert sum(e.values()) == 19
                Fp = F_poly(Bm, D)
                if first:                                   # premise (expensive): once per config
                    assert vanishes_twice(Fp)
                    stats["premise_checked"] += 1
                    first = False
                d, mdl = pred_def(Fp), PR.local_ok(e)
                assert d, ("lemma fails?!", gen.__name__, D)
                assert mdl, ("model coordinates fail", gen.__name__, D)
                stats[gen.__name__ + ":points"] += 1
            stats[gen.__name__ + ":configs"] += 1
    print("C1 real double blocking 32-multisets: lemma conclusion and model predicate hold at every "
          "multiplicity-1 point:", dict(stats))


# ---------------------------------------------------------------- C2
def random_profile_multiset(D):
    """multiset of 32 points containing D once; every line through D has weight >= 2."""
    pen = PR.pencil(D)
    cuts = sorted(rng.sample(range(19 + 11), 11))           # random weak composition of 19 into 12
    parts = [b - a - 1 for a, b in zip([-1] + cuts, cuts + [30])]
    assert sum(parts) == 19 and len(parts) == 12
    Bm = collections.Counter([D])
    for (pos, nm), e in zip(pen, parts):
        others = sorted(PR.LINE_PTS[nm] - {D})
        for _ in range(e + 1):
            Bm[rng.choice(others)] += 1
    return Bm


def test_C2(ntrial=6000):
    cnt = collections.Counter()
    for _ in range(ntrial):
        D = rand_point()
        Bm = random_profile_multiset(D)
        assert sum(Bm.values()) == 32 and Bm[D] == 1
        d, mdl = pred_def(F_poly(Bm, D)), pred_model(Bm, D)
        assert d == mdl, (D, Bm)
        cnt[d] += 1
    print("C2 random pencil profiles (not blocking): definition-level predicate == model predicate in "
          "%d/%d trials; true in %d (expected about %d = 1/121)" % (ntrial, ntrial, cnt[True], ntrial // 121))
    assert cnt[True] > 0


# ---------------------------------------------------------------- D
def test_D():
    # exhaustive: cap 2, S = 12
    T = PR.local_table(12, [2] * Q)
    got = {tuple(int(v) for v in r) for r in T}
    want = set()
    for e in itertools.product(range(3), repeat=Q):
        if sum(e) == 12 and PR.local_ok(e):
            want.add(e)
    assert got == want
    print("D  table(S=12,cap=2) == brute force over 3^11 vectors: %d rows   OK" % len(got))
    # the production tables: every row satisfies the predicate; random vectors agree on membership
    for (S, cap) in [(15, 4), (14, 5), (13, 5), (12, 4)]:
        Tfull = PR.local_table(S, [cap] * Q)
        rows = {tuple(int(v) for v in r) for r in Tfull}
        for r in rng.sample(sorted(rows), 300):
            assert sum(r) == S and max(r) <= cap and PR.local_ok(r)
        hit = 0
        for _ in range(20000):
            e = [0] * Q
            for _ in range(S):
                while True:
                    i = rng.randrange(Q)
                    if e[i] < cap:
                        e[i] += 1
                        break
            ok = PR.local_ok(e)
            assert ok == (tuple(e) in rows)
            hit += ok
        Ts = PR.local_table(S, [cap] * Q, supp=(4, 8))
        srows = {tuple(int(v) for v in r) for r in Ts}
        assert srows == {r for r in rows if 4 <= sum(1 for v in r if v > 0) <= 8}
        print("D  table(S=%d,cap=%d): %d rows (%d with support in [4,8]); 300 rows re-checked; "
              "20000 random vectors agree on membership (%d members)" % (S, cap, len(rows), len(srows), hit))


if __name__ == "__main__" and len(sys.argv) == 1:
    test_A()
    test_B()
    test_D()
    test_C1()
    test_C2()
    print("ALL LEMMA TESTS PASSED")


# ---------------------------------------------------------------- C3 (added later; run: python test_lemma.py C3)
def test_C3(nconf=40):
    """support claim of gpt_theory_1 sec.3 (unconditional part): at a multiplicity-1 point D of a
    real double blocking 32-multiset with every line through D of excess <= 10:
        e <= 8 on every line, and v(D) = #positive lines is 12 or in [5,9]."""
    cnt = collections.Counter()
    for gen in (two_lines_plus8, line_plus_triangle_plus2):
        for _ in range(nconf):
            Bm = gen()
            assert min(weights(Bm).values()) >= 2
            for D in [p for p, k in Bm.items() if k == 1]:
                e = excess_at(Bm, D)
                if max(e.values()) > 10:
                    cnt[gen.__name__ + ":skipped (a line of excess > 10 through D)"] += 1
                    continue
                v = sum(1 for x in e.values() if x > 0)
                assert max(e.values()) <= 8, (D, e)
                assert v == 12 or 5 <= v <= 9, (D, e)
                cnt[gen.__name__ + (":v=12" if v == 12 else ":v in [5,9]")] += 1
    print("C3 support claim on real double blocking multisets:", dict(sorted(cnt.items())))


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "C3":
    test_C3()
