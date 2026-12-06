# -*- coding: utf-8 -*-
"""
Counting test with local types (no plane search):  for a class (t,s,c) is there an
integer solution of the double-counting system below?  If not, the class is excluded
by counting + lemma (1) + (H31) alone.  (A solution of the system proves nothing.)

inner type  tau  = multiset of the positive excesses on the 12 lines through a point of B
                   (partition of 19, 5..9 parts, parts <= t-2, realisable on PG(1,11) with
                   the two gap coefficients zero  -> from prune.local_table)
outer type sigma = same for a point not in B (partition of 8, parts <= t-2; no lemma)
unknowns  n_tau, m_sigma (numbers of points of each type), y_j (lines of excess j)
  sum n = 32, sum m = 101
  for j>=1:  sum_tau n_tau #j(tau) = (j+2) y_j ;  sum_sigma m_sigma #j(sigma) = (10-j) y_j
  j=0     :  sum n (12-len tau) = 2 y_0        ;  sum m (12-len sigma) = 10 y_0
  moments :  sum y = 133, sum j y_j = 118, sum C(j,2) y_j = 127
  class   :  t>s: y_{t-2}=1, y_j=0 (s-2<j<t-2), y_{s-2}>=1 ;  t=s: y_{t-2}>=2
  on L (one fixed (t-2)-line): a_tau<=n_tau (tau contains t-2), sum a = t,
             b_sigma<=m_sigma (sigma contains t-2), sum b = 12-t, and the pair count of
             B\\L:  sum a*EnIn + sum b*EnOut = C(32-t,2)
  on M (one fixed (s-2)-line != L) the same with s;  the point P0 = L∩M has a type
             containing both parts (inner if c=1, outer if c=0).
"""
import sys, itertools, collections
import numpy as np
import prune as PR
from prune import Q


def partitions(n, maxpart, maxlen):
    def rec(n, mx, ln):
        if n == 0:
            yield ()
            return
        if ln == 0:
            return
        for a in range(min(n, mx), 0, -1):
            for r in rec(n - a, a, ln - 1):
                yield (a,) + r
    return list(rec(n, maxpart, maxlen))


_inner_cache = {}


def inner_types():
    """all realisable inner types (k=8), as dict type -> number of table rows found."""
    if _inner_cache:
        return _inner_cache
    out = collections.Counter()
    for mx in range(3, 9):
        T = PR.local_table(19 - mx, [mx] * Q)            # largest part at infinity
        for row in T.tolist():
            typ = tuple(sorted([mx] + [v for v in row if v > 0], reverse=True))
            out[typ] += 1
    _inner_cache.update(out)
    return _inner_cache


def brute_realisable(mu):
    """independent check: put mu[0] at inf, mu[1] at 0, mu[2] at 1, the rest anywhere."""
    rest = mu[3:]
    for pos in itertools.permutations(range(2, 11), len(rest)):
        e = [0] * Q
        e[0], e[1] = mu[1], mu[2]
        for p, v in zip(pos, rest):
            e[p] = v
        if PR.local_ok(e):
            return True
    return False


def C2(x):
    return x * (x - 1) // 2


def en_in(tau, j):
    r = list(tau); r.remove(j)
    return sum(C2(e + 1) for e in r)


def en_out(sig, j):
    r = list(sig); r.remove(j)
    return sum(C2(e + 2) for e in r) + (11 - len(r)) * 1


def class_feasible(t, s, c, use_h31=True, verbose=False):
    from ortools.sat.python import cp_model
    cap = t - 2
    IT = [tau for tau in inner_types() if max(tau) <= cap and (not use_h31 or 5 <= len(tau) <= 9)
          and len(tau) <= 11]
    OT = partitions(8, cap, 8)
    m = cp_model.CpModel()
    n = {tau: m.NewIntVar(0, 32, "n") for tau in IT}
    mo = {sg: m.NewIntVar(0, 101, "m") for sg in OT}
    y = {j: m.NewIntVar(0, 133, "y%d" % j) for j in range(cap + 1)}
    m.Add(sum(n.values()) == 32); m.Add(sum(mo.values()) == 101)
    for j in range(1, cap + 1):
        m.Add(sum(n[tau] * tau.count(j) for tau in IT) == (j + 2) * y[j])
        m.Add(sum(mo[sg] * sg.count(j) for sg in OT) == (10 - j) * y[j])
    m.Add(sum(n[tau] * (12 - len(tau)) for tau in IT) == 2 * y[0])
    m.Add(sum(mo[sg] * (12 - len(sg)) for sg in OT) == 10 * y[0])
    m.Add(sum(y.values()) == 133)
    m.Add(sum(j * y[j] for j in y) == 118)
    m.Add(sum(C2(j) * y[j] for j in y) == 127)
    if t > s:
        m.Add(y[t - 2] == 1)
        for j in range(s - 1, t - 2):
            m.Add(y[j] == 0)
        m.Add(y[s - 2] >= 1)
    else:
        m.Add(y[t - 2] >= 2)
    # the two special lines
    lines = {}
    for nm, j, pts in (("L", t - 2, t), ("M", s - 2, s)):
        a = {tau: m.NewIntVar(0, pts, "a") for tau in IT if j in tau}
        b = {sg: m.NewIntVar(0, 12 - pts, "b") for sg in OT if j in sg}
        m.Add(sum(a.values()) == pts); m.Add(sum(b.values()) == 12 - pts)
        m.Add(sum(a[tau] * en_in(tau, j) for tau in a) + sum(b[sg] * en_out(sg, j) for sg in b) == C2(32 - pts))
        lines[nm] = (a, b)
    aL, bL = lines["L"]; aM, bM = lines["M"]
    if t > s:                                              # L is the only (t-2)-line
        for tau in aL:
            m.Add(aL[tau] == n[tau] * tau.count(t - 2))
        for sg in bL:
            m.Add(bL[sg] == mo[sg] * sg.count(t - 2))
    def both(typ):
        r = list(typ)
        if (t - 2) not in r:
            return False
        r.remove(t - 2)
        return (s - 2) in r
    if c == 1:
        p = {tau: m.NewBoolVar("p") for tau in IT if both(tau)}
        m.Add(sum(p.values()) == 1)
        for tau in IT:
            pv = p.get(tau, 0)
            if tau in p:
                m.Add(pv <= aL[tau]); m.Add(pv <= aM[tau])
            m.Add(aL.get(tau, 0) + aM.get(tau, 0) - pv <= n[tau])
        for sg in OT:
            m.Add(bL.get(sg, 0) + bM.get(sg, 0) <= mo[sg])
    else:
        p = {sg: m.NewBoolVar("p") for sg in OT if both(sg)}
        m.Add(sum(p.values()) == 1)
        for sg in OT:
            pv = p.get(sg, 0)
            if sg in p:
                m.Add(pv <= bL[sg]); m.Add(pv <= bM[sg])
            m.Add(bL.get(sg, 0) + bM.get(sg, 0) - pv <= mo[sg])
        for tau in IT:
            m.Add(aL.get(tau, 0) + aM.get(tau, 0) <= n[tau])
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = 120
    sol.parameters.num_workers = 1
    st = sol.Solve(m)
    name = sol.StatusName(st)
    info = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        info = dict(y={j: sol.Value(y[j]) for j in y},
                    inner={tau: sol.Value(n[tau]) for tau in IT if sol.Value(n[tau])},
                    outer={sg: sol.Value(mo[sg]) for sg in OT if sol.Value(mo[sg])})
    return name, len(IT), len(OT), info


def selftest_energy():
    """the pair-count identity on random sets: for any 32-set B and any line M,
       sum over points D of M of (inner: sum C(e+1,2) / outer: sum C(e+2,2) over the other
       11 lines through D) = C(32-|M∩B|,2)."""
    import random, model
    rng = random.Random(3)
    for _ in range(20):
        B = set(rng.sample(model.POINTS, 32))
        Mco = rng.choice(sorted(model.IND_LINES))
        M = model.IND_LINES[Mco]
        tot = 0
        for D in M:
            for co, l in model.IND_LINES.items():
                if co != Mco and D in l:
                    k = len(l & B) - (1 if D in B else 0)       # points of B\M on l
                    tot += C2(k)
        assert tot == C2(32 - len(M & B))
    print("energy identity OK on 20 random (set, line) pairs")


if __name__ == "__main__":
    selftest_energy()
    it = inner_types()
    allp = [p for p in partitions(19, 8, 11) if len(p) >= 2]
    print("inner types realisable (any number of parts, parts<=8):", len(it), "of", len(allp), "partitions of 19 with <=11 parts")
    h = [tau for tau in it if 5 <= len(tau) <= 9]
    print("  with 5..9 parts:", len(h), "of", len([p for p in allp if 5 <= len(p) <= 9]))
    # cross-check a sample with the brute-force placement
    import random
    rng = random.Random(1)
    sample = rng.sample([p for p in allp if 5 <= len(p) <= 8], 25)
    for mu in sample:
        assert brute_realisable(mu) == (mu in it), mu
    print("  brute-force placement agrees on 25 sampled partitions")
    for cap in range(4, 9):
        tt = sorted(tau for tau in h if max(tau) <= cap)
        allc = [p for p in allp if 5 <= len(p) <= 9 and max(p) <= cap]
        miss = sorted(set(allc) - set(tt), reverse=True)
        print("cap %d (t=%d): %d realisable of %d; excluded: %s" % (cap, cap + 2, len(tt), len(allc), miss[:40]))
    for (t, s, c) in [(6, 6, 0), (6, 6, 1), (7, 6, 1), (7, 7, 1), (8, 6, 1), (8, 7, 1), (9, 6, 1),
                      (8, 8, 1), (9, 7, 1), (9, 8, 1), (9, 9, 1), (10, 6, 1), (10, 7, 1), (10, 8, 1), (10, 9, 1)]:
        st, ni, no, info = class_feasible(t, s, c)
        print("class", (t, s, c), "inner types", ni, "outer types", no, "->", st, flush=True)
        if info and "-v" in sys.argv:
            print("   ", info)
