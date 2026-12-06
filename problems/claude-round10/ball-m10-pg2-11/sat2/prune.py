# -*- coding: utf-8 -*-
"""
Pass 2: pruned model for 32-point double blocking sets in PG(2,11).

Everything here that goes beyond ../sat/model.py is a REDUNDANT constraint that is
valid only under the hypothesis  (H31): no 31-point double blocking set exists
(-> every point of a 32-point double blocking set B is essential), together with
the local lemma (1) of gpt_theory_1.md (k = 8):

  for P in B, with e(M) = |M∩B| - 2 on the 12 lines M through P and any projective
  coordinate on the pencil (one line at infinity, the others at tau in F_11),
        E_P(Z) = prod_{tau in F_11} (Z - tau)^{e_tau}
  has  [Z^9] E_P = [Z^10] E_P = 0 (mod 11).         (lemma (1); needs only |B| = 32)
  With (H31):  5 <= #{M through P : e(M) > 0} <= 9.

Pencil coordinates used (checked in test_lemma.py to be projective coordinates):
  P0=(0:0:1)      : L at inf, M at 0, line Y=lam X at lam
  (0:1:u) on L    : L at inf, line Z=uY+vX at v
  (1:0:v) on M    : M at inf, line Z=uY+vX at u
  (1:lam:z) off   : line Y=lam X at inf, line Z=uY+(z-u lam)X at u
"""
import sys, os, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "sat"))
import model                                              # noqa: E402
from model import Q, F, NZ, P0, pt_L, pt_M, pt_off, POINTS, VAR, model_lines  # noqa: E402

INF = "inf"
LINES = model_lines()                                     # list of (name, frozenset(points))
LINE_PTS = {name: pts for name, pts in LINES}


def pencil(p):
    """the 12 lines through point p as list of (position, line name); position in {INF,0..10}."""
    if p == P0:
        return [(INF, ("L",)), (0, ("M",))] + [(lam, ("pencil", lam)) for lam in NZ]
    if p[0] == 0:                                         # (0:1:u)
        u = p[2]
        return [(INF, ("L",))] + [(v, ("uv", u, v)) for v in F]
    if p[1] == 0:                                         # (1:0:v)
        v = p[2]
        return [(INF, ("M",))] + [(u, ("uv", u, v)) for u in F]
    lam, z = p[1], p[2]
    return [(INF, ("pencil", lam))] + [(u, ("uv", u, (z - u * lam) % Q)) for u in F]


# ----------------------------------------------------------------------------
# the local predicate, straight from the statement of the lemma
# ----------------------------------------------------------------------------
def poly_mul_lin(c, tau):
    """multiply polynomial c (list, c[i] = coeff of Z^i) by (Z - tau) mod 11."""
    out = [0] * (len(c) + 1)
    for i, a in enumerate(c):
        out[i + 1] = (out[i + 1] + a) % Q
        out[i] = (out[i] - tau * a) % Q
    return out


def local_coeffs(e):
    """e: dict/list tau -> excess (tau in 0..10).  returns ([Z^9]E, [Z^10]E) mod 11."""
    c = [1]
    for tau in F:
        for _ in range(e[tau]):
            c = poly_mul_lin(c, tau)
    c = c + [0] * 11
    return c[9], c[10]


def local_ok(e):
    """lemma (1), k=8: the two gap coefficients vanish.  e must be >= 0 everywhere."""
    if any(e[tau] < 0 for tau in F):
        return False
    return local_coeffs(e) == (0, 0)


# ----------------------------------------------------------------------------
# table generation (numpy DP over positions 0..10, top coefficients only)
#   [Z^j] prod (Z-tau)^{e_tau}  =  [W^{S-j}] prod (1 - tau W)^{e_tau},   S = sum e
# ----------------------------------------------------------------------------
_tab_cache = {}


def local_table(S, caps, lo=None, supp=None):
    """All e in prod_{tau}[lo[tau]..caps[tau]] with sum S and both gap coefficients 0.
    supp=(a,b): additionally a <= #{tau: e_tau>0} <= b.   Returns int8 array (rows x 11)."""
    caps = tuple(caps)
    lo = tuple(lo) if lo is not None else (0,) * Q
    key = (S, caps, lo, supp)
    if key in _tab_cache:
        return _tab_cache[key]
    assert S >= 10
    J = S - 9                                             # need W^J and W^(J-1)
    E = np.zeros((1, 0), dtype=np.int8)
    sm = np.zeros(1, dtype=np.int64)
    pol = np.zeros((1, J + 1), dtype=np.int64)
    pol[0, 0] = 1
    for tau in F:
        rest_hi = sum(caps[tau + 1:])
        rest_lo = sum(lo[tau + 1:])
        newE, newS, newP = [], [], []
        # powers of (1 - tau W) truncated at W^J
        base = np.zeros(J + 1, dtype=np.int64)
        base[0] = 1
        pw = base.copy()
        for e in range(0, caps[tau] + 1):
            if e > 0:
                nxt = pw.copy()
                nxt[1:] = (nxt[1:] - tau * pw[:-1]) % Q
                pw = nxt
            if e < lo[tau]:
                continue
            ok = (sm + e + rest_lo <= S) & (sm + e + rest_hi >= S)
            if not ok.any():
                continue
            p0 = pol[ok]
            # truncated product p0 * pw
            pr = np.zeros_like(p0)
            for j in range(J + 1):
                if pw[j]:
                    pr[:, j:] = (pr[:, j:] + pw[j] * p0[:, :J + 1 - j]) % Q
            newP.append(pr)
            newS.append(sm[ok] + e)
            newE.append(np.hstack([E[ok], np.full((int(ok.sum()), 1), e, dtype=np.int8)]))
        if not newE:
            E = np.zeros((0, tau + 1), dtype=np.int8); sm = np.zeros(0, dtype=np.int64)
            pol = np.zeros((0, J + 1), dtype=np.int64)
            continue
        E, sm, pol = np.vstack(newE), np.concatenate(newS), np.vstack(newP)
    good = (sm == S) & (pol[:, J] == 0) & (pol[:, J - 1] == 0)
    T = E[good]
    if supp is not None:
        k = (T > 0).sum(axis=1)
        T = T[(k >= supp[0]) & (k <= supp[1])]
    _tab_cache[key] = T
    return T


# ----------------------------------------------------------------------------
# pruned CP-SAT model
# ----------------------------------------------------------------------------
ALL_PRUNE = ("P", "L", "M", "two", "lin")


def branch_tables(b):
    """the tables used in branch b: dict key -> (line names in column order, table array).
    keys: ("P",), ("L",u), ("M",v)."""
    t, s, c, U, V = b["t"], b["s"], b["c"], sorted(b["U"]), sorted(b["V"])
    cap = s - 2
    out = {}
    if c == 1:
        # pencil at P0: position 0 is M with excess s-2 (fixed), inf is L (excess t-2 > 0)
        T = local_table(21 - t, [cap] * Q, lo=[cap] + [0] * 10, supp=(4, 8))   # M counted in supp
        out[("P",)] = ([("pencil", lam) for lam in NZ], T[:, 1:])
    for u in U:
        caps = [cap] * Q
        T = local_table(21 - t, caps, supp=(4, 8))
        out[("L", u)] = ([("uv", u, v) for v in F], T)
    for v in V:
        T = local_table(21 - s, [cap] * Q, supp=(4, 8))
        out[("M", v)] = ([("uv", u, v) for u in F], T)
    return out


def build_pruned(b, n=32, prune=ALL_PRUNE, plant=None, base=True, upper=True,
                 tab_keys=None, two_points=None, fix_exc=None):
    """CP-SAT model.  base=True: the round-1 base model (same constraint list
    model.branch_constraints).  prune: which redundant families to add:
       "P"   table at P0 (c=1)                     [lemma (1) + H31 support bounds]
       "L"   tables at the chosen points of L\\P0   [same]
       "M"   tables at the chosen points of M\\P0   [same]
       "two" for each off-axis point Q: #2-lines through Q in [3,7] if Q in B   [H31]
             (and >= 4 if Q not in B: implied by the base model)
       "lin" linear equalities/bounds implied by the base model alone
             (pencil sums through axis points, c=0: all lines through P0 are 2-lines)
    base=False is used only by the encoding tests (planted sets, one family at a time):
    then the excess variables range over [-2,10] and no line/total constraint is posted.
    tab_keys / two_points (tests only): restrict the table / two-line families to the
    given table keys / off-axis points."""
    from ortools.sat.python import cp_model
    t, s, c, U, V = b["t"], b["s"], b["c"], set(b["U"]), set(b["V"])
    m = cp_model.CpModel()
    x = {v: m.NewBoolVar("x%d" % v) for v in range(1, 134)}
    fixed, cards = model.branch_constraints(b, n=n, upper=upper)
    for v, val in fixed.items():
        m.Add(x[v] == val)
    if base:
        for name, vs, lo, hi in cards:
            m.AddLinearConstraint(sum(x[v] for v in vs), lo, hi)
    if plant is not None:
        Bn = {model.normalise(p) for p in plant}
        for p in POINTS:
            m.Add(x[VAR[p]] == int(p in Bn))
    need_e = any(k in prune for k in ("P", "L", "M", "two", "lin"))
    e = {}
    if need_e:
        for name, pts in LINES:
            if name[0] in ("L", "M"):
                continue
            lo, hi = (0, s - 2) if base else (-2, 10)
            if base and "lin" in prune and name[0] == "uv":
                # implied by base: through a non-chosen point of L the other 11 lines have
                # total excess 10-t; same on M with 10-s.
                if name[1] not in U:
                    hi = min(hi, 10 - t)
                if name[2] not in V:
                    hi = min(hi, 10 - s)
            ev = m.NewIntVar(lo, hi, "e_" + "_".join(map(str, name)))
            m.Add(ev == sum(x[VAR[p]] for p in pts) - 2)
            e[name] = ev
    if fix_exc:                       # sub-branch: prescribed excess on some lines (row split)
        for nm, val in fix_exc.items():
            m.Add(e[tuple(nm)] == val)
    if "lin" in prune:
        for u in F:
            m.Add(sum(e[("uv", u, v)] for v in F) == (21 - t if u in U else 10 - t))
        for v in F:
            m.Add(sum(e[("uv", u, v)] for u in F) == (21 - s if v in V else 10 - s))
        if c == 1:
            m.Add(sum(e[("pencil", lam)] for lam in NZ) == 23 - t - s)
        else:
            for lam in NZ:
                m.Add(e[("pencil", lam)] == 0)
    tabs = branch_tables(b) if any(k in prune for k in ("P", "L", "M")) else {}
    for key, (names, T) in tabs.items():
        if key[0] not in prune:
            continue
        if tab_keys is not None and key not in tab_keys:      # tests only
            continue
        m.AddAllowedAssignments([e[nm] for nm in names], T.tolist())
    if "two" in prune:
        b2 = {}
        for name in e:
            z = m.NewBoolVar("two_" + "_".join(map(str, name)))
            m.Add(e[name] == 0).OnlyEnforceIf(z)
            m.Add(e[name] != 0).OnlyEnforceIf(z.Not())
            b2[name] = z
        for p in POINTS:
            if p == P0 or p[0] == 0 or p[1] == 0:
                continue
            if two_points is not None and p not in two_points:  # tests only
                continue
            tw = sum(b2[nm] for _, nm in pencil(p))
            m.Add(tw >= 4 - x[VAR[p]])
            m.Add(tw <= 12 - 5 * x[VAR[p]])
    return m, x


def solve_pruned(b, time_limit=600, workers=1, seed=0, params=None, **kw):
    from ortools.sat.python import cp_model
    import time
    m, x = build_pruned(b, **kw)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = time_limit
    sol.parameters.num_workers = workers
    sol.parameters.random_seed = seed
    if params:
        for k, v in params.items():
            setattr(sol.parameters, k, v)
    t0 = time.time()
    st = sol.Solve(m)
    dt = time.time() - t0
    pts = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        pts = [p for p in POINTS if sol.Value(x[VAR[p]])]
    return sol.StatusName(st), dt, pts


def pending_branches():
    """the 132 branches of the 210 that have no INFEASIBLE record in ../sat/runs.jsonl."""
    import json
    done = set()
    for line in open(os.path.join(HERE, "..", "sat", "runs.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        if r["status"] == "INFEASIBLE" and r.get("n", 32) == 32:
            done.add(r["id"])
    return [b for b in model.branches("gpt") if model.branch_id(b) not in done], done


if __name__ == "__main__":
    import time
    for (S, cap) in [(15, 4), (14, 4), (14, 5), (13, 4), (13, 5), (13, 6), (12, 4), (12, 5), (12, 6), (12, 7)]:
        t0 = time.time()
        T = local_table(S, [cap] * Q, supp=(4, 8))
        print("S=%d cap=%d rows=%d  (%.1fs)" % (S, cap, len(T), time.time() - t0), flush=True)
    pb, done = pending_branches()
    print("pending", len(pb), "done", len([1 for b in model.branches('gpt') if model.branch_id(b) in done]))
